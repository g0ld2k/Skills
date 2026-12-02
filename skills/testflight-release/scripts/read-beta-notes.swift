import CryptoKit
import Foundation

private struct LocalizationPage: Decodable {
    struct Record: Decodable {
        let attributes: Localization
    }

    struct Links: Decodable {
        let next: URL?
    }

    let data: [Record]
    let links: Links
}

private struct Localization: Codable {
    let locale: String
    let whatsNew: String?
}

private struct BuildNotes: Encodable {
    let buildID: String
    let localizations: [Localization]
}

private enum ReadError: Error {
    case invalidArguments
    case missingCredentials
    case invalidPrivateKey
    case invalidEndpoint
    case requestFailed(String, Int?)
}

private let apiHost = "api.appstoreconnect.apple.com"

private func base64URL(_ data: Data) -> String {
    data.base64EncodedString()
        .replacingOccurrences(of: "+", with: "-")
        .replacingOccurrences(of: "/", with: "_")
        .replacingOccurrences(of: "=", with: "")
}

private func makeToken() throws -> String {
    let environment = ProcessInfo.processInfo.environment
    guard
        let issuer = environment["ASC_ISSUER_ID"], !issuer.isEmpty,
        let keyID = environment["ASC_KEY_ID"], !keyID.isEmpty,
        let path = environment["ASC_PRIVATE_KEY_PATH"], !path.isEmpty
    else { throw ReadError.missingCredentials }

    let key: P256.Signing.PrivateKey
    do {
        key = try P256.Signing.PrivateKey(pemRepresentation: String(contentsOfFile: path, encoding: .utf8))
    } catch {
        throw ReadError.invalidPrivateKey
    }

    let header = try JSONSerialization.data(withJSONObject: ["alg": "ES256", "kid": keyID, "typ": "JWT"])
    let claims = try JSONSerialization.data(withJSONObject: [
        "iss": issuer,
        "exp": Int(Date().timeIntervalSince1970) + 600,
        "aud": "appstoreconnect-v1",
    ])
    let unsigned = "\(base64URL(header)).\(base64URL(claims))"
    let signature = try key.signature(for: Data(unsigned.utf8))
    return "\(unsigned).\(base64URL(signature.rawRepresentation))"
}

private func readNotes(buildID: String, token: String) async throws -> BuildNotes {
    let path = "/v1/builds/\(buildID)/betaBuildLocalizations"
    var next = URL(string: "https://\(apiHost)\(path)?limit=200")
    var seen: Set<URL> = []
    var localizations: [Localization] = []
    while let url = next {
        guard url.scheme == "https", url.host == apiHost, url.path == path, seen.insert(url).inserted else {
            throw ReadError.invalidEndpoint
        }
        var request = URLRequest(url: url, timeoutInterval: 30)
        request.setValue("Bearer \(token)", forHTTPHeaderField: "Authorization")
        let (data, response) = try await URLSession.shared.data(for: request)
        let status = (response as? HTTPURLResponse)?.statusCode
        guard status == 200 else { throw ReadError.requestFailed(buildID, status) }
        let page = try JSONDecoder().decode(LocalizationPage.self, from: data)
        localizations.append(contentsOf: page.data.map(\.attributes))
        next = page.links.next
    }
    return BuildNotes(buildID: buildID, localizations: localizations)
}

do {
    let buildIDs = Array(CommandLine.arguments.dropFirst())
    guard !buildIDs.isEmpty, buildIDs.allSatisfy({ $0.range(of: #"\A[A-Za-z0-9_-]+\z"#, options: .regularExpression) != nil }) else {
        throw ReadError.invalidArguments
    }

    let token = try makeToken()
    var notes: [BuildNotes] = []
    for buildID in buildIDs {
        notes.append(try await readNotes(buildID: buildID, token: token))
    }
    let encoder = JSONEncoder()
    encoder.outputFormatting = [.prettyPrinted, .sortedKeys]
    FileHandle.standardOutput.write(try encoder.encode(notes))
    FileHandle.standardOutput.write(Data("\n".utf8))
} catch {
    let message: String
    switch error {
    case ReadError.invalidArguments:
        message = "Usage: swift read-beta-notes.swift <build-id> [<build-id> ...]"
    case ReadError.missingCredentials:
        message = "Configure ASC_ISSUER_ID, ASC_KEY_ID, and ASC_PRIVATE_KEY_PATH."
    case ReadError.invalidPrivateKey:
        message = "Could not load the App Store Connect signing key."
    case ReadError.invalidEndpoint:
        message = "App Store Connect returned an invalid pagination URL."
    case let ReadError.requestFailed(buildID, status):
        message = "Could not read notes for build \(buildID). HTTP status \(status.map(String.init) ?? "unavailable")."
    default:
        message = "Could not read or decode App Store Connect beta build notes."
    }
    FileHandle.standardError.write(Data("\(message)\n".utf8))
    exit(1)
}
