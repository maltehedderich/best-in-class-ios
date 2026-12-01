// WorkoutCell.swift, StreakBadge.swift, AboutViewController.swift — workout tracker (UIKit)

import UIKit
import Combine

final class StreakBadge: UIView {
    let label = UILabel()

    override init(frame: CGRect) {
        super.init(frame: frame)
        backgroundColor = .systemOrange
        layer.cornerRadius = 12
        label.font = .preferredFont(forTextStyle: .caption1)
        label.adjustsFontForContentSizeCategory = true
        label.textColor = .white
        label.translatesAutoresizingMaskIntoConstraints = false
        addSubview(label)
        translatesAutoresizingMaskIntoConstraints = false
        NSLayoutConstraint.activate([
            widthAnchor.constraint(equalToConstant: 64),
            heightAnchor.constraint(equalToConstant: 24),
            label.centerXAnchor.constraint(equalTo: centerXAnchor),
            label.centerYAnchor.constraint(equalTo: centerYAnchor),
        ])
    }

    required init?(coder: NSCoder) { fatalError() }
}

final class WorkoutCell: UITableViewCell {
    private let nameLabel = UILabel()
    private let durationLabel = UILabel()
    private let notesLabel = UILabel()
    private let badge = StreakBadge()
    private let topRow = UIStackView()

    override init(style: UITableViewCell.CellStyle, reuseIdentifier: String?) {
        super.init(style: style, reuseIdentifier: reuseIdentifier)

        // Brand font for workout names
        nameLabel.font = UIFont(name: "AvenirNext-Heavy", size: 20)

        durationLabel.font = .preferredFont(forTextStyle: .headline)
        durationLabel.numberOfLines = 1

        notesLabel.font = .preferredFont(forTextStyle: .body)
        notesLabel.adjustsFontForContentSizeCategory = true
        notesLabel.numberOfLines = 0

        topRow.axis = .horizontal
        topRow.alignment = .firstBaseline
        topRow.spacing = 8
        [nameLabel, durationLabel, badge].forEach { topRow.addArrangedSubview($0) }

        let column = UIStackView(arrangedSubviews: [topRow, notesLabel])
        column.axis = .vertical
        column.spacing = 4
        column.translatesAutoresizingMaskIntoConstraints = false
        contentView.addSubview(column)
        NSLayoutConstraint.activate([
            column.topAnchor.constraint(equalTo: contentView.layoutMarginsGuide.topAnchor),
            column.bottomAnchor.constraint(equalTo: contentView.layoutMarginsGuide.bottomAnchor),
            column.leadingAnchor.constraint(equalTo: contentView.layoutMarginsGuide.leadingAnchor),
            column.trailingAnchor.constraint(equalTo: contentView.layoutMarginsGuide.trailingAnchor),
        ])
    }

    required init?(coder: NSCoder) { fatalError() }

    func configure(with workout: Workout) {
        nameLabel.text = workout.name                 // "Upper Body Strength"
        durationLabel.text = workout.formattedDuration // "45 min · 320 kcal"
        notesLabel.text = workout.notes
        badge.label.text = "🔥 \(workout.streak)"
    }
}

final class AboutViewController: UIViewController {
    override func viewDidLoad() {
        super.viewDidLoad()
        view.backgroundColor = .systemBackground

        let icon = UIImageView(image: UIImage(named: "AppIconLarge"))
        let title = UILabel()
        title.font = .preferredFont(forTextStyle: .title1)
        title.adjustsFontForContentSizeCategory = true
        title.text = "RepCounter"

        let blurb = UILabel()
        blurb.font = .preferredFont(forTextStyle: .body)
        blurb.adjustsFontForContentSizeCategory = true
        blurb.numberOfLines = 0
        blurb.text = "RepCounter is made by two friends in Leeds who got tired of losing track of their sets. …"

        let version = UILabel()
        version.font = .preferredFont(forTextStyle: .footnote)
        version.adjustsFontForContentSizeCategory = true
        version.text = "Version 3.2 (418)"

        let stack = UIStackView(arrangedSubviews: [icon, title, blurb, version])
        stack.axis = .vertical
        stack.alignment = .center
        stack.spacing = 16
        stack.translatesAutoresizingMaskIntoConstraints = false
        view.addSubview(stack)
        NSLayoutConstraint.activate([
            stack.topAnchor.constraint(equalTo: view.safeAreaLayoutGuide.topAnchor, constant: 32),
            stack.leadingAnchor.constraint(equalTo: view.readableContentGuide.leadingAnchor),
            stack.trailingAnchor.constraint(equalTo: view.readableContentGuide.trailingAnchor),
        ])

        registerForTraitChanges([UITraitPreferredContentSizeCategory.self]) { (self: Self, _) in
            self.view.setNeedsLayout()
        }
    }
}
