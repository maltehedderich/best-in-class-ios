// Forkful: app root and the recipe list (UIKit).

import UIKit

final class AppRouter {
    func makeRootViewController() -> UIViewController {
        if UIDevice.current.userInterfaceIdiom == .pad {
            let split = UISplitViewController(style: .doubleColumn)
            split.setViewController(LibrarySidebarViewController(), for: .primary)
            split.setViewController(UINavigationController(rootViewController: RecipeListViewController()), for: .secondary)
            return split
        } else {
            // iPhone: one navigation stack, sections switched with a segmented control.
            return UINavigationController(rootViewController: RecipeListViewController())
        }
    }
}

final class RecipeListViewController: UIViewController, UITableViewDataSource, UITableViewDelegate {
    private let tableView = UITableView(frame: .zero, style: .insetGrouped)
    private let sectionControl = UISegmentedControl(items: ["Recipes", "Meal Plan", "Groceries"])
    private var recipes: [Recipe] = []

    override func viewDidLoad() {
        super.viewDidLoad()
        title = "Recipes"
        navigationItem.titleView = sectionControl
        sectionControl.selectedSegmentIndex = 0
        // Each segment swaps in a completely different screen (planner calendar, grocery checklist).
        sectionControl.addTarget(self, action: #selector(sectionChanged), for: .valueChanged)
        tableView.dataSource = self
        tableView.delegate = self
        view.addSubview(tableView)
        tableView.frame = view.bounds
    }

    @objc private func sectionChanged() {
        switch sectionControl.selectedSegmentIndex {
        case 1: show(MealPlanViewController(), sender: self)
        case 2: show(GroceryListViewController(), sender: self)
        default: break
        }
    }

    func tableView(_ tableView: UITableView, numberOfRowsInSection section: Int) -> Int { recipes.count + 1 }

    func tableView(_ tableView: UITableView, cellForRowAt indexPath: IndexPath) -> UITableViewCell {
        let cell = UITableViewCell(style: .subtitle, reuseIdentifier: nil)
        if indexPath.row == recipes.count {
            cell.textLabel?.text = "New Recipe…"
        } else {
            cell.textLabel?.text = recipes[indexPath.row].name
            cell.detailTextLabel?.text = "\(recipes[indexPath.row].minutes) min"
        }
        cell.accessoryType = .disclosureIndicator
        return cell
    }

    func tableView(_ tableView: UITableView, didSelectRowAt indexPath: IndexPath) {
        tableView.deselectRow(at: indexPath, animated: true)
        if indexPath.row == recipes.count {
            let editor = UINavigationController(rootViewController: RecipeEditorViewController())
            present(editor, animated: true)          // "New Recipe…" opens a sheet
        } else {
            navigationController?.pushViewController(RecipeDetailViewController(recipe: recipes[indexPath.row]), animated: true)
        }
    }
}
