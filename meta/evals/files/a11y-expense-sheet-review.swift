// SplitTotalsViewController.swift — shared-expenses app (UIKit)

import UIKit

final class ExpenseCell: UITableViewCell {
    static let reuseID = "ExpenseCell"

    let titleLabel = UILabel()
    let payerLabel = UILabel()
    let amountLabel = UILabel()
    let settledIcon = UIImageView()

    override init(style: UITableViewCell.CellStyle, reuseIdentifier: String?) {
        super.init(style: style, reuseIdentifier: reuseIdentifier)
        titleLabel.font = .preferredFont(forTextStyle: .body)
        titleLabel.adjustsFontForContentSizeCategory = true
        payerLabel.font = .preferredFont(forTextStyle: .footnote)
        payerLabel.adjustsFontForContentSizeCategory = true
        amountLabel.font = .preferredFont(forTextStyle: .body)
        amountLabel.adjustsFontForContentSizeCategory = true
        settledIcon.isAccessibilityElement = true
        settledIcon.accessibilityLabel = "Settled"
        [titleLabel, payerLabel, amountLabel, settledIcon].forEach { contentView.addSubview($0) }
        // layout omitted
    }

    required init?(coder: NSCoder) { fatalError() }

    func configure(with expense: Expense) {
        titleLabel.text = expense.title                 // "Groceries"
        payerLabel.text = "Paid by \(expense.payer)"    // "Paid by Sam"
        amountLabel.text = expense.formattedAmount      // "$42.10"
        settledIcon.image = UIImage(systemName: expense.isSettled ? "checkmark.circle.fill" : "circle")
        settledIcon.accessibilityLabel = expense.isSettled ? "Settled" : "Not settled"
    }
}

/// Slides up over the expense list. Shows who owes whom.
final class TotalsSheetView: UIView {
    private let dimmingView = UIView()
    private let summaryStack = UIStackView()
    private let settleControl = SwipeToSettleControl()

    func present(over parent: UIView) {
        dimmingView.backgroundColor = UIColor.black.withAlphaComponent(0.4)
        dimmingView.frame = parent.bounds
        dimmingView.addGestureRecognizer(UITapGestureRecognizer(target: self, action: #selector(close)))
        parent.addSubview(dimmingView)
        parent.addSubview(self)
        addSubview(summaryStack)
        addSubview(settleControl)
        // animate the sheet up from the bottom edge…
    }

    @objc private func close() {
        UIView.animate(withDuration: 0.25) {
            self.transform = CGAffineTransform(translationX: 0, y: self.bounds.height)
            self.dimmingView.alpha = 0
        } completion: { _ in
            self.dimmingView.removeFromSuperview()
            self.removeFromSuperview()
        }
    }
}

/// "Slide to settle up" — the thumb has to be dragged all the way to the right.
final class SwipeToSettleControl: UIView {
    private let thumb = UIImageView(image: UIImage(systemName: "arrow.right.circle.fill"))
    private let hintLabel = UILabel()
    var onSettle: (() -> Void)?

    override init(frame: CGRect) {
        super.init(frame: frame)
        hintLabel.text = "Slide to settle up"
        addSubview(hintLabel)
        addSubview(thumb)
        thumb.isUserInteractionEnabled = true
        thumb.addGestureRecognizer(UIPanGestureRecognizer(target: self, action: #selector(handlePan(_:))))
    }

    required init?(coder: NSCoder) { fatalError() }

    @objc private func handlePan(_ pan: UIPanGestureRecognizer) {
        let x = pan.translation(in: self).x
        thumb.transform = CGAffineTransform(translationX: max(0, x), y: 0)
        if pan.state == .ended, x > bounds.width - thumb.bounds.width {
            onSettle?()
        }
    }
}

final class SplitTotalsViewController: UIViewController {
    private let tableView = UITableView()
    private let splitEvenlySwitch = UISwitch()
    private let customAmountsView = CustomAmountsView()   // per-person amount fields
    private let headerDivider = UIImageView(image: UIImage(named: "wavy-divider"))
    private let addButton = UIButton(type: .system)

    override func viewDidLoad() {
        super.viewDidLoad()
        title = "Ski Trip"
        headerDivider.isAccessibilityElement = false     // purely decorative

        addButton.setTitle("Add expense", for: .normal)
        addButton.addTarget(self, action: #selector(addExpense), for: .touchUpInside)

        splitEvenlySwitch.isOn = true
        splitEvenlySwitch.addTarget(self, action: #selector(splitChanged), for: .valueChanged)
        customAmountsView.isHidden = true

        navigationItem.rightBarButtonItem = UIBarButtonItem(title: "Totals", style: .plain,
                                                            target: self, action: #selector(showTotals))
        // table setup, layout omitted
    }

    @objc private func splitChanged() {
        // Reveals four new text fields under the switch
        customAmountsView.isHidden = splitEvenlySwitch.isOn
    }

    @objc private func showTotals() {
        let sheet = TotalsSheetView()
        sheet.present(over: view)
    }

    @objc private func addExpense() { /* push the editor */ }
}
