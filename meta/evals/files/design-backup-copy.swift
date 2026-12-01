// SnapVault: the backup screen and its settings (SwiftUI).

import SwiftUI

struct BackupView: View {
    @StateObject private var model = BackupModel()

    var body: some View {
        List {
            Section {
                Button("Back Up Now") { model.startBackup() }
                if model.isRunning {
                    Text("\(model.remaining) photos remaining")
                }
            }
            Section("Recent Backups") {
                ForEach(model.history) { run in
                    // e.g. "2026-11-30 21:14:09 +0000"
                    Text(run.finishedAt.description)
                }
            }
            Section("Albums") {
                ForEach(model.albums) { album in
                    HStack {
                        Text(album.name)
                        Spacer()
                        Button("Delete", role: .destructive) { model.delete(album) }
                    }
                }
            }
        }
        .navigationTitle("Backup")
        .alert("Error", isPresented: $model.showError) {
            Button("OK") {}
        } message: {
            // e.g. "The operation couldn't be completed. (NSURLErrorDomain error -1009.)"
            Text(model.lastError?.localizedDescription ?? "Unknown error")
        }
    }
}

struct StorageSettingsView: View {
    @ObservedObject var model: BackupModel

    var body: some View {
        Form {
            Section {
                Button("Initiate Full Re-Sync Sequence") { model.resync() }
            }
            Section {
                Button("Clear Cache") { model.clearCache() }
            } footer: {
                Text("The thumbnail cache stores downscaled JPEG representations of every asset in the local Core Data store along with EXIF metadata and perceptual hashes used by the deduplication pipeline. Clearing it forces regeneration on next launch, which may temporarily increase CPU usage and battery drain while hashes are recomputed, but can reclaim significant disk space.")
            }
            Section("Plan") {
                Text("Vault Plus: $" + String(model.monthlyPrice) + " / month")   // monthlyPrice is a Double, e.g. 2.99
            }
        }
        .navigationTitle("Storage")
    }
}
