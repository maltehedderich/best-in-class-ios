---
type: api
title: AppIntent
summary: An intent is a struct with a title, parameters and perform(). The return type decides whether it yields a value, speaks a dialog or does both.
aliases: [AppIntent, perform, "@Parameter", IntentResult, ReturnsValue, ProvidesDialog, needsValueError, AppDependencyManager, "@Dependency", parameter resolution]
domains: [technologies]
frameworks: [swiftui]
platforms: [iphone, ipad]
sources: [tech-siri-shortcuts pp.1293-1295, tech-siri-shortcuts pp.1298-1301, tech-siri-shortcuts p.1304, tech-siri-shortcuts p.1306]
currency: updated
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-01
---

# AppIntent

`AppIntent` is the App Intents protocol behind every shortcut. A struct that adopts it gives a title and description, declares its parameters, and implements `perform()`, where the work happens [@tech-siri-shortcuts pp.1293-1294]. The same struct can run from the app, a widget and Siri [@tech-siri-shortcuts p.1304]. Rules on when to vend one are on [App Shortcuts](app-shortcuts.md).

## When to use

- If you want a custom shortcut → adopt `AppIntent`; the three jobs are the title and description, the parameters and `perform()`. [@tech-siri-shortcuts pp.1293-1294]
- If the intent needs a value the user may not have given → throw `needsValueError` from `perform()` to prompt for it. The same prompt can enforce that a value is supplied, or disambiguate between existing values. [@tech-siri-shortcuts p.1301]
- If `perform()` returns a value, a spoken dialog or both → declare each in the return type and include `IntentResult`; the samples list it first. [@tech-siri-shortcuts pp.1298-1300]
- If the app, a widget and Siri run the same action → the author leans on the intent and calls it from `Button(intent:)` rather than keep a second code path. [@tech-siri-shortcuts p.1304]
- If the intent needs an object from the app → register it with `AppDependencyManager` and inject it with `@Dependency`. [@tech-siri-shortcuts p.1306]
- If the system should know the intent exists → list it in an `AppShortcutsProvider`; see [AppShortcutsProvider](appshortcutsprovider.md). [@tech-siri-shortcuts p.1295]

## Symbols

| Symbol | Kind | What it does | Page |
|---|---|---|---|
| `AppIntent` | protocol | Makes the struct an intent | [@tech-siri-shortcuts p.1293] |
| `title` | static `LocalizedStringResource` | The intent's title | [@tech-siri-shortcuts p.1294] |
| `description` | static `IntentDescription` | A one-line description | [@tech-siri-shortcuts p.1294] |
| `@Parameter(title:)` | property wrapper | Declares an input. Supports `Bool`, `Int`, `Double`, `String`, `Duration`, `Date`, `Decimal`, `Measurement`, `URL`, arrays and sets, `IntentPerson`, `IntentFile`, `AppEnum` enumerations with static values, and `AppEntity` types | [@tech-siri-shortcuts pp.1294-1295] |
| `perform()` | `async throws` method | Runs the logic; must return `some IntentResult` | [@tech-siri-shortcuts p.1294; @tech-siri-shortcuts p.1298] |
| `IntentResult` | protocol | The base of what `perform()` returns | [@tech-siri-shortcuts p.1298] |
| `ReturnsValue<Int>` | protocol | The intent returns a value, here an `Int` | [@tech-siri-shortcuts p.1299] |
| `ProvidesDialog` | protocol | The intent speaks or shows a text result | [@tech-siri-shortcuts p.1299] |
| `.result(value:dialog:)`, `.result(dialog:)` | static functions | Build the return value | [@tech-siri-shortcuts pp.1294-1295; @tech-siri-shortcuts p.1299] |
| `IntentDialog(stringLiteral:)` | initializer | Wraps the string to speak | [@tech-siri-shortcuts p.1294] |
| `$phrase.needsValueError(_:)` | method on the parameter's projected value | Asks the user for a missing value | [@tech-siri-shortcuts p.1301] |
| `AppDependencyManager.shared.add(dependency:)` | method | Registers an object when the app initializes | [@tech-siri-shortcuts p.1306] |
| `@Dependency` | property wrapper | Reads the registered object in an intent or an `EntityQuery` | [@tech-siri-shortcuts p.1306] |
| `Button(intent:label:)` | initializer | A SwiftUI button that runs an intent; needs the App Intents import | [@tech-siri-shortcuts p.1304] |

## Example

The book's complete shortcut: it asks for a phrase and speaks it. The three numbered comments in the original mark the title and description, the parameter and `perform()` [@tech-siri-shortcuts pp.1294-1295]; [full listing](../raw/chapters/tech-siri-shortcuts.md#p1294).

```swift
// Adapted from [@tech-siri-shortcuts p.1294]
struct SayPhraseIntent: AppIntent {
    static var title: LocalizedStringResource = "Say a phrase."
    static var description = IntentDescription("Repeats a phrase you type in.")

    @Parameter(title: "Phrase")
    var phrase: String?

    init() { self.phrase = nil }
    init(phrase: String) { self.phrase = phrase }

    func perform() async throws -> some ProvidesDialog {
        guard let providedPhrase = phrase else {
            throw $phrase.needsValueError("What phrase do you want to say?")
        }
        return .result(dialog: IntentDialog(stringLiteral: providedPhrase))
    }
}
```

An intent that returns a value and a dialog lists both after `IntentResult` [@tech-siri-shortcuts pp.1299-1300]:

```swift
public func perform() async throws -> some IntentResult & ReturnsValue<Int> & ProvidesDialog {
    let total = numberOne + numberTwo
    return .result(value: total, dialog: "You added \(numberOne) and \(numberTwo) together, the sum is \(total)")
}
```

Use the intent from the app's own UI as the widget and Siri use it, in a `Button` [@tech-siri-shortcuts p.1304]; [full listing](../raw/chapters/tech-siri-shortcuts.md#p1304).

```swift
// Adapted from [@tech-siri-shortcuts p.1304]
struct ShortcutsFig1View: View {
    @State private var phrase: String = ""

    var body: some View {
        Form {
            TextField("Enter a phrase...", text: $phrase)
            Button(intent: SayPhraseIntent(phrase: phrase), label: {
                Text("Speak Phrase")
            })
        }
        // …
    }
}
```

Register a dependency when the app initializes, then read it in the intent [@tech-siri-shortcuts p.1306]:

```swift
init() {
    AppDependencyManager.shared
                        .add(dependency: myDataManager)
}

struct MyIntent: AppIntent {
    @Dependency
    private var dao: DataAccessObject
    // Rest of intent code
}
```

## Gotchas

- Give the intent a default initializer and one that takes its parameters. Without them it may not work in other targets or never run; the compiler and framework cannot synthesize them. [@tech-siri-shortcuts p.1300]
- Keep `IntentResult` in a return type that combines several result types. Without it the code still compiles, but `perform()` never runs. [@tech-siri-shortcuts p.1300]
- The first sample returns `some ProvidesDialog` with no `IntentResult` (p.1294), while p.1298 says `perform()` must return `some IntentResult`, and p.1300 says a return type that combines several result types without it compiles but never runs `perform()`. The book does not settle which applies to the single-type form. [@tech-siri-shortcuts p.1294; @tech-siri-shortcuts p.1298; @tech-siri-shortcuts p.1300]
- To debug, add the intent to a new shortcut in the Shortcuts app on the Simulator, run it, and break on `perform()` with LLDB. [@tech-siri-shortcuts p.1298]
- The same dependency pattern works for `AppIntent` and `EntityQuery` conformers. [@tech-siri-shortcuts p.1306]
- If intents run in a widget as well as the app → expect to register the dependencies in the `WidgetBundle` too. [@tech-siri-shortcuts p.1306]
- Before iOS 16, the same result took an intents definition file and deliberate parameter resolution. [@tech-siri-shortcuts p.1295]
- **Not in the book:** a widget-side dependency registration; p.1306 only says it is likely needed. [@tech-siri-shortcuts p.1306]
- **Not in the book:** what `DataAccessObject` and `myDataManager` are, or where the `init()` lives; the sample prints only the two snippets. [@tech-siri-shortcuts p.1306]
- **Not in the book:** how `AppEnum` and `AppEntity` types are written. p.1295 names them as parameter types and prints no sample. [@tech-siri-shortcuts p.1295]

## Since the book

- **Apple docs:** The result protocols `ProvidesDialog` and `ReturnsValue` refine `IntentResult`, and `perform()` returns a `PerformResult` that conforms to `IntentResult`. Apple's `IntentResult` example combines `ReturnsValue<Int> & OpensAppIntent` without `IntentResult`, while its "Creating your first app intent" article lists `IntentResult` first in a combined type. ([Apple: IntentResult](https://developer.apple.com/documentation/appintents/intentresult), [Apple: ProvidesDialog](https://developer.apple.com/documentation/appintents/providesdialog), [Apple: ReturnsValue](https://developer.apple.com/documentation/appintents/returnsvalue), [Apple: PerformResult](https://developer.apple.com/documentation/appintents/appintent/performresult), [Apple: Creating your first app intent](https://developer.apple.com/documentation/appintents/creating-your-first-app-intent), checked 2026-12-01)
- **Apple docs:** `init()` is a requirement of the `AppIntent` protocol, yet Apple's own intent examples declare no initializer; the documentation does not say whether it is synthesized. ([Apple: AppIntent](https://developer.apple.com/documentation/appintents/appintent), [Apple: init()](https://developer.apple.com/documentation/appintents/appintent/init%28%29), checked 2026-12-01)
- **iOS 26, iOS 27:** `allowedExecutionTargets` (iOS 27) restricts which target may run an intent (the main app, an App Intents extension or a widget extension), and `supportedModes` says whether it runs in the foreground, the background or both; its reference gives iOS 26, while the App Intents updates page lists it under June 2026. Apple says to register dependencies with `AppDependencyManager` as early as possible, because the system can run intents soon after the app or an app extension launches. ([Apple: allowedExecutionTargets](https://developer.apple.com/documentation/appintents/appintent/allowedexecutiontargets), [Apple: supportedModes](https://developer.apple.com/documentation/appintents/appintent/supportedmodes), [Apple: App Intents updates](https://developer.apple.com/documentation/updates/appintents), [Apple: Creating your first app intent](https://developer.apple.com/documentation/appintents/creating-your-first-app-intent), checked 2026-12-01)
- **iOS 27:** The App Intents Testing framework runs intents out of process, as Siri and Shortcuts do, for integration tests; Apple still recommends breaking on `perform()` while the intent runs from the Shortcuts app. ([Apple: App Intents Testing](https://developer.apple.com/documentation/appintentstesting), [Apple: Verifying your App Intents implementation](https://developer.apple.com/documentation/appintents/verifying-your-app-intents-implementation), checked 2026-12-01)
- **iOS 27:** `EntityCollection` and `SystemShortcut` join the supported parameter types. ([Apple: Adding parameters to an app intent](https://developer.apple.com/documentation/appintents/adding-parameters-to-an-app-intent), [Apple: EntityCollection](https://developer.apple.com/documentation/appintents/entitycollection), [Apple: SystemShortcut](https://developer.apple.com/documentation/appintents/systemshortcut), checked 2026-12-01)
- **Book gap:** Model app-specific parameter data as an `AppEntity`, which the system resolves through your queries, or an `AppEnum`, a static set of options; Apple's "Adding parameters to an app intent" lists every supported type. ([Apple: Adding parameters to an app intent](https://developer.apple.com/documentation/appintents/adding-parameters-to-an-app-intent), checked 2026-12-01)

## Related

- [App Shortcuts](app-shortcuts.md): what makes a good shortcut, how many, and sharing code with widgets
- [AppShortcutsProvider](appshortcutsprovider.md): the struct that hands intents to the system, with phrases and symbols
- [Interactive widgets](interactive-widgets.md): the same intent behind a widget's button or toggle
- [Smart Stack relevance](smart-stack-relevance.md): raising a widget's rank in Smart Stacks
- Playbooks that use this page: [Add a widget](add-a-widget.md), [Surface app content across the system](surface-app-content.md)
