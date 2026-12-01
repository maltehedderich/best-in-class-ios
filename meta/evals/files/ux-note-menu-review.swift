// Scribble — NotesListView.swift
// The main list of notes. Pinned notes show in a horizontal grid above it (PinnedNotesGrid.swift,
// which has no long-press menu yet; we'll get to it).

import SwiftUI

struct NotesListView: View {
    @ObservedObject var store: NotesStore
    @State private var openNote: Note?

    var body: some View {
        NavigationStack {
            VStack {
                PinnedNotesGrid(notes: store.pinned)
                List(store.notes) { note in
                    NoteRow(note: note)
                        .onTapGesture { openNote = note }
                        .contextMenu {
                            Section("Note options") {
                                Button { openNote = note } label: { Label("Open", systemImage: "doc.text") }
                            }
                            Divider()
                            Button { store.togglePin(note) } label: { Label("Pin", systemImage: "pin") }
                            Divider()
                            Button { store.duplicate(note) } label: { Label("Duplicate", systemImage: "plus.square.on.square") }
                            Divider()
                            Menu {
                                ForEach(store.folders) { folder in
                                    Menu(folder.name) {
                                        ForEach(folder.subfolders) { sub in
                                            Button(sub.name) { store.move(note, to: sub) }
                                        }
                                    }
                                }
                            } label: { Label("Move", systemImage: "folder") }
                            Divider()
                            // Export as PDF lives only here: there is no other button for it in the app.
                            Button { store.exportPDF(note) } label: { Label("Export as PDF", systemImage: "doc.richtext") }
                            Divider()
                            Button { store.lock(note) } label: { Label("Lock", systemImage: "lock") }
                            Button { store.showWordCount(note) } label: { Label("Word Count", systemImage: "number") }
                            Button { store.printNote(note) } label: { Label("Print", systemImage: "printer") }
                            Button { store.showHistory(note) } label: { Label("Version History", systemImage: "clock") }
                            Divider()
                            Button(role: .destructive) { store.delete(note) } label: {
                                Label("Delete", systemImage: "trash")
                            }
                        }
                }
            }
            .navigationTitle("Notes")
            .navigationDestination(item: $openNote) { note in
                NoteEditorView(note: note)
            }
        }
    }
}
