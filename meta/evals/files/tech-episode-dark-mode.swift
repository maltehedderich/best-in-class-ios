import UIKit

extension UIColor {
    static let brandTeal = UIColor(red: 0.0, green: 0.55, blue: 0.60, alpha: 1)
    static let notesGray = UIColor(white: 0.35, alpha: 1)
}

final class EpisodeViewController: UIViewController {
    private let artworkView = UIImageView()
    private let titleLabel = UILabel()
    private let showNotesLabel = UILabel()
    private let playButton = UIButton(type: .system)
    private let headerBlur = UIVisualEffectView(effect: UIBlurEffect(style: .systemThinMaterial))
    private let headerLabel = UILabel()

    override func viewDidLoad() {
        super.viewDidLoad()

        titleLabel.font = .preferredFont(forTextStyle: .title2)
        showNotesLabel.font = .preferredFont(forTextStyle: .footnote)
        showNotesLabel.textColor = .notesGray
        playButton.backgroundColor = .brandTeal
        playButton.setTitleColor(.white, for: .normal)

        // Sticky header over the artwork: blur plus a vibrant label
        let vibrancy = UIVibrancyEffect(blurEffect: UIBlurEffect(style: .systemThinMaterial), style: .secondaryLabel)
        let vibrancyView = UIVisualEffectView(effect: vibrancy)
        headerLabel.text = "Now Playing"
        vibrancyView.contentView.addSubview(headerLabel)
        headerBlur.contentView.addSubview(vibrancyView)

        [artworkView, titleLabel, showNotesLabel, playButton, headerBlur].forEach(view.addSubview)
        layout()
        applyTheme()
    }

    override func traitCollectionDidChange(_ previousTraitCollection: UITraitCollection?) {
        super.traitCollectionDidChange(previousTraitCollection)
        applyTheme()
        let style = traitCollection.userInterfaceStyle == .dark ? "dark" : "light"
        Analytics.log("appearance_changed", properties: ["style": style])
    }

    private func applyTheme() {
        let isDark = traitCollection.userInterfaceStyle == .dark
        view.backgroundColor = isDark ? .black : .white
        titleLabel.textColor = isDark ? .white : .black
    }

    @objc private func showTranscript() {
        let transcript = TranscriptViewController()
        present(UINavigationController(rootViewController: transcript), animated: true)
    }

    private func layout() { /* Auto Layout constraints omitted */ }
}

final class TranscriptViewController: UIViewController {
    private let textView = UITextView()

    override func viewDidLoad() {
        super.viewDidLoad()
        let isDark = traitCollection.userInterfaceStyle == .dark
        view.backgroundColor = isDark ? .black : .white
        textView.backgroundColor = view.backgroundColor
        textView.textColor = isDark ? .white : .black
        textView.font = .preferredFont(forTextStyle: .body)
        view.addSubview(textView)
    }
}

final class WelcomeViewController: UIViewController {
    // Onboarding hero: a bright yellow sunburst illustration, one PNG in the asset catalog
    private let heroView = UIImageView(image: UIImage(named: "welcome-sunburst"))

    override func viewDidLoad() {
        super.viewDidLoad()
        view.backgroundColor = .systemBackground
        view.addSubview(heroView)
    }
}
