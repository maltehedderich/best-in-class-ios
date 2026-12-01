// LiftLog: the workout log screen (UIKit).

import UIKit

final class WorkoutLogViewController: UITableViewController {
    private var sets: [WorkoutSet] = []
    private let haptic = UIImpactFeedbackGenerator(style: .heavy)

    override func viewDidLoad() {
        super.viewDidLoad()
        title = "Today"
        navigationItem.rightBarButtonItem = UIBarButtonItem(systemItem: .add, primaryAction: UIAction { [weak self] _ in
            self?.haptic.impactOccurred()
            self?.addSet()
        })
        SyncService.shared.onSyncFinished = { _ in
            // nothing shown yet
        }
    }

    // Called when a weight or reps text field ends editing.
    func didCommitEdit(of set: WorkoutSet) {
        haptic.impactOccurred()
        store.save(set)
        let alert = UIAlertController(title: "Saved!", message: "Your set was saved successfully.", preferredStyle: .alert)
        alert.addAction(UIAlertAction(title: "OK", style: .default))
        present(alert, animated: true)
    }

    override func tableView(_ tableView: UITableView, commit editingStyle: UITableViewCell.EditingStyle,
                            forRowAt indexPath: IndexPath) {
        guard editingStyle == .delete else { return }
        haptic.impactOccurred()
        store.delete(sets[indexPath.row])          // permanent, also removed from the server on next sync
        sets.remove(at: indexPath.row)
        tableView.deleteRows(at: [indexPath], with: .automatic)
    }

    @objc func finishWorkout() {
        haptic.impactOccurred()
        store.finish(sets)
        navigationController?.popViewController(animated: true)
    }

    @objc func stepperChanged(_ sender: UIStepper) {
        haptic.impactOccurred()                    // every +/- tap on the rest timer
        restTimer.seconds = Int(sender.value)
    }
}
