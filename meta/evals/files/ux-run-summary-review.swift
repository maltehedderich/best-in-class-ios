// Stride — RunSummaryViewController.swift
// Shown after a run finishes. We're about to launch in Germany, Japan, China and Saudi Arabia.
// Distances are stored in miles on our backend.

import UIKit

final class RunSummaryViewController: UIViewController {
    private let run: RunResult   // distanceMiles: Double, duration: TimeInterval, isPersonalBest: Bool

    private let headlineLabel = UILabel()
    private let distanceLabel = UILabel()
    private let notesLabel = UILabel()
    private let shareButton = UIButton(type: .system)

    init(run: RunResult) {
        self.run = run
        super.init(nibName: nil, bundle: nil)
    }
    required init?(coder: NSCoder) { fatalError() }

    override func viewDidLoad() {
        super.viewDidLoad()
        view.backgroundColor = .systemBackground

        headlineLabel.font = .preferredFont(forTextStyle: .largeTitle)
        headlineLabel.textAlignment = .left
        headlineLabel.text = run.isPersonalBest
            ? NSLocalizedString("Crushed it! You smoked your PR 🔥", comment: "Headline after a personal best")
            : NSLocalizedString("Nice run!", comment: "Headline after a normal run")
        // Green = good result, red = slower than last time
        headlineLabel.textColor = run.isPersonalBest ? .systemGreen : .systemRed

        distanceLabel.font = .preferredFont(forTextStyle: .title2)
        distanceLabel.textAlignment = .left
        distanceLabel.text = String(format: "%.2f miles", run.distanceMiles)

        notesLabel.font = .preferredFont(forTextStyle: .body)
        notesLabel.numberOfLines = 0
        notesLabel.textAlignment = .natural
        notesLabel.text = NSLocalizedString("Keep your streak going: your next run is planned for tomorrow morning.",
                                            comment: "Encouragement under the run summary")

        shareButton.setTitle(NSLocalizedString("Tap here to share your run with friends", comment: "Share button"), for: .normal)
        shareButton.titleLabel?.numberOfLines = 1

        [headlineLabel, distanceLabel, notesLabel, shareButton].forEach {
            $0.translatesAutoresizingMaskIntoConstraints = false
            view.addSubview($0)
        }
        let guide = view.readableContentGuide
        NSLayoutConstraint.activate([
            headlineLabel.topAnchor.constraint(equalTo: view.safeAreaLayoutGuide.topAnchor, constant: 24),
            headlineLabel.leadingAnchor.constraint(equalTo: guide.leadingAnchor),
            headlineLabel.trailingAnchor.constraint(equalTo: guide.trailingAnchor),
            distanceLabel.topAnchor.constraint(equalTo: headlineLabel.bottomAnchor, constant: 12),
            distanceLabel.leadingAnchor.constraint(equalTo: guide.leadingAnchor),
            notesLabel.topAnchor.constraint(equalTo: distanceLabel.bottomAnchor, constant: 16),
            notesLabel.leadingAnchor.constraint(equalTo: guide.leadingAnchor),
            notesLabel.trailingAnchor.constraint(equalTo: guide.trailingAnchor),
            shareButton.topAnchor.constraint(equalTo: notesLabel.bottomAnchor, constant: 32),
            shareButton.centerXAnchor.constraint(equalTo: view.centerXAnchor),
            shareButton.widthAnchor.constraint(equalToConstant: 260),
            shareButton.heightAnchor.constraint(equalToConstant: 44)
        ])
    }
}
