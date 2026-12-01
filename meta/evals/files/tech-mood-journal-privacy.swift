import SwiftUI
import HealthKit
import LocalAuthentication

// Info.plist has NSFaceIDUsageDescription: "Unlock your journal with Face ID."

@main
struct MoodJournalApp: App {
    @StateObject private var store = JournalStore()

    var body: some Scene {
        WindowGroup {
            LockedJournalView()
                .environmentObject(store)
                .onOpenURL { url in
                    // moodjournal://reset wipes everything (used by our support team)
                    if url.host == "reset" {
                        store.deleteAllEntries()
                        UserDefaults.standard.removeObject(forKey: "sessionToken")
                    }
                }
        }
    }
}

final class SessionManager {
    func signIn(email: String, password: String) async throws {
        let token = try await API.login(email: email, password: password)
        UserDefaults.standard.set(token, forKey: "sessionToken")
    }
}

final class SleepService {
    private let health = HKHealthStore()
    private let sleepType = HKCategoryType(.sleepAnalysis)

    func requestAccessOnce() async {
        guard !UserDefaults.standard.bool(forKey: "healthAuthorized") else { return }
        try? await health.requestAuthorization(toShare: [], read: [sleepType])
        UserDefaults.standard.set(true, forKey: "healthAuthorized")
    }

    func lastNightHours() async throws -> Double {
        // Access was granted during onboarding, so just query.
        try await SleepQuery(type: sleepType).hours(in: health)
    }
}

struct LockedJournalView: View {
    @EnvironmentObject private var store: JournalStore
    @State private var isUnlocked = false

    var body: some View {
        NavigationStack {
            List(store.entries) { entry in
                EntryRow(entry: entry)
            }
            .navigationTitle("Journal")
        }
        .overlay {
            if !isUnlocked {
                Rectangle()
                    .fill(.ultraThinMaterial)
                    .ignoresSafeArea()
            }
        }
        .animation(.easeOut, value: isUnlocked)
        .onAppear {
            Task { isUnlocked = await unlock() }
        }
    }

    private func unlock() async -> Bool {
        let context = LAContext()
        do {
            return try await context.evaluatePolicy(.deviceOwnerAuthentication,
                                                    localizedReason: "Unlock your journal.")
        } catch {
            return false
        }
    }
}
