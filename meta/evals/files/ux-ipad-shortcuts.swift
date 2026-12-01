// Inkwell (iPad, UIKit) — LibraryViewController.swift (trimmed)
// Every screen declares its own shortcuts like this.

import UIKit

final class LibraryViewController: UIViewController, UITableViewDelegate {
    private let tableView = UITableView(frame: .zero, style: .insetGrouped)
    private var dataSource: UITableViewDiffableDataSource<Int, Document.ID>!

    override var canBecomeFirstResponder: Bool { true }

    override func viewDidAppear(_ animated: Bool) {
        super.viewDidAppear(animated)
        becomeFirstResponder()
    }

    override var keyCommands: [UIKeyCommand]? {
        var commands = [
            UIKeyCommand(title: "New Document", action: #selector(newDocument), input: "n", modifierFlags: .command),
            UIKeyCommand(title: "Search", action: #selector(focusSearch), input: "f", modifierFlags: .command)
        ]
        // Only offer Archive when something is selected
        if tableView.indexPathForSelectedRow != nil {
            commands.append(UIKeyCommand(title: "Archive", action: #selector(archiveSelected), input: "e", modifierFlags: .command))
        }
        return commands
    }

    override func viewDidLoad() {
        super.viewDidLoad()
        tableView.delegate = self
        tableView.allowsFocus = true
        tableView.selectionFollowsFocus = true
    }

    func tableView(_ tableView: UITableView, didSelectRowAt indexPath: IndexPath) {
        guard let id = dataSource.itemIdentifier(for: indexPath) else { return }
        openDocument(id)
    }

    override func pressesBegan(_ presses: Set<UIPress>, with event: UIPressesEvent?) {
        // Space toggles the quick preview panel
        for press in presses where press.key?.keyCode == .keyboardSpacebar {
            togglePreviewPanel()
        }
    }

    @objc private func newDocument() { /* ... */ }
    @objc private func focusSearch() { /* ... */ }
    @objc private func archiveSelected() { /* ... */ }
    private func openDocument(_ id: Document.ID) { /* push editor */ }
    private func togglePreviewPanel() { /* ... */ }
}
