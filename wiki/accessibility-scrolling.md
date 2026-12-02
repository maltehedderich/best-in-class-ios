---
type: topic
title: Accessibility scrolling and page turns
summary: "Custom paging views override accessibilityScroll, post pageScrolled after a scroll, and set causesPageTurn so read-all continues onto the next page."
aliases: [accessibilityScroll, causesPageTurn, pageScrolled, UIAccessibilityPageScrolledNotification, three-finger swipe, automatic page turning]
domains: [accessibility]
frameworks: [uikit]
platforms: [iphone, ipad]
sources: [a11y-navigation pp.180-184, a11y-reading p.147, a11y-notifications pp.252-253]
currency: current
currency_checked: 2026-12-01
status: draft
last_reviewed: 2026-12-02
---

# Accessibility scrolling and page turns

VoiceOver users scroll or page content with a three-finger swipe up or down [@a11y-navigation p.180]. Table and collection views handle this for you. A custom control that pages through content has to implement it, and with one more trait, VoiceOver turns its pages by itself while it reads [@a11y-navigation pp.181-183].

## Rules

- If a custom view scrolls or pages its content and doesn't get scrolling for free from a scroll view or similar control → implement accessibility scrolling yourself. [@a11y-navigation pp.181-182]
- Do it in three steps: override `accessibilityScroll(_:)`, add the `.causesPageTurn` trait, and post `.pageScrolled` when the scroll succeeded. [@a11y-navigation p.181]
- Return `false` when you can't move in that direction: on the first or last page, or for a direction you don't handle. [@a11y-navigation pp.182-183]
- Take the return value seriously: unlike `accessibilityPerformEscape()`, which nearly always returns `true`, here `false` tells the system the beginning or end of the content is reached. [@a11y-navigation p.184]
- Make the view an accessibility element and give it `.causesPageTurn` in its initializer. Without the trait, reading the view through doesn't page on by itself. [@a11y-navigation p.183]
- Pass `.pageScrolled` a string with the new position, such as "Page 1 of 4". Posting the same string again tells the user the bounds are reached. [@a11y-notifications pp.252-253]
- If a long-form reading view should go on to the next page once its content has been read → use the same override and trait. [@a11y-reading p.147]

## How it works

The three parts work together [@a11y-navigation pp.181-183]:

| Part | Role | Page |
|---|---|---|
| `accessibilityScroll(_ direction: UIAccessibilityScrollDirection) -> Bool` | Called on an accessibility scroll; you page in that direction and report success | [@a11y-navigation pp.181-183] |
| `.causesPageTurn` trait | Tells the accessibility engine the element turns pages, so reading continues onto the next one | [@a11y-navigation p.183; @a11y-reading p.147] |
| `.pageScrolled` notification | Posted by you after the scroll; a11y-reading calls it `UIAccessibilityPageScrolledNotification` | [@a11y-notifications p.252; @a11y-reading p.147] |

- If the method returns `false`, the system calls the same method on the parent view. [@a11y-navigation p.181]
- After a three-finger swipe in Settings, VoiceOver names the focused row and the total ("Row 34 of 122"). [@a11y-navigation p.180]
- When VoiceOver has read the whole view, for example after a two-finger swipe down, the system calls `accessibilityScroll(_:)` so reading goes on with the next page. [@a11y-navigation pp.183-184]
- The direction works like the search direction of a custom rotor's predicate; see [UIAccessibilityCustomRotor](uiaccessibilitycustomrotor.md). [@a11y-reading p.147]

## Implementation

The cited pages show no SwiftUI code for accessibility scrolling.

### UIKit

A documentation view pages between functions. `docs`, `activeDoc` and `setActiveDoc(doc:)` belong to the view [@a11y-navigation pp.182-183] ([full listing](../raw/chapters/a11y-navigation.md#p182)):

```swift
// Adapted from [@a11y-navigation pp.182-183]
override func accessibilityScroll(_ direction: UIAccessibilityScrollDirection) -> Bool {
    guard let currentDocIndex = docs.firstIndex(where: { $0 == activeDoc }) else {
        return false
    }
    var nextDoc: Doc?
    switch direction {
    case .previous, .left:
        if currentDocIndex == 0 { return false }
        nextDoc = docs[currentDocIndex - 1]
    case .next, .right:
        if currentDocIndex == (docs.count - 1) { return false }
        nextDoc = docs[currentDocIndex + 1]
    default:
        return false
    }
    setActiveDoc(doc: nextDoc)
    UIAccessibility.post(notification: .pageScrolled, argument: nil)
    return true
}
```

The view's initializer sets the other two parts [@a11y-navigation p.183]:

```swift
isAccessibilityElement = true
accessibilityTraits = [.causesPageTurn]
```

The notification catalog passes the position instead of `nil` [@a11y-notifications p.253]:

```swift
UIAccessibility.post(notification: .pageScrolled, argument: "Page 1 of 2")
```

## Pitfalls

- The sample posts `.pageScrolled` with `nil`, while the notification catalog says to pass the new position as a string. [@a11y-navigation p.183; @a11y-notifications pp.252-253]
- The initializer assigns the trait set instead of adding to it. On assigning versus adding traits, see [Accessibility traits](accessibility-traits.md#pitfalls). [@a11y-navigation p.183]
- **Not in the book:** the cited pages don't say which `UIAccessibilityScrollDirection` value each three-finger swipe sends. The sample handles `.previous`, `.left`, `.next` and `.right` and returns `false` for any other direction. [@a11y-navigation pp.182-183]

## How to test

1. Present the view with VoiceOver on and swipe with three fingers: it should move to the next or previous page, and stop at the first and last. [@a11y-navigation p.180; @a11y-navigation p.183]
2. Swipe down with two fingers: VoiceOver reads the current page, then turns to the next one by itself. [@a11y-navigation pp.183-184]

The gestures are on [VoiceOver gestures](voiceover-gestures.md).

## Since the book

- **Book gap:** Apple's reference sides with the notification catalog: post `.pageScrolled` after `accessibilityScroll(_:)` with a string that describes the new scroll position, such as "Page 19 of 27"; the same string received again tells the user scrolling has reached a boundary. ([Apple: pageScrolled](https://developer.apple.com/documentation/uikit/uiaccessibility/notification/pagescrolled), checked 2026-12-01)
- **Book gap:** Apple's VoiceOver gesture guide names each three-finger swipe by the page scroll it does: swipe down scrolls up one page, swipe up scrolls down, swipe right scrolls left, swipe left scrolls right. The `up`, `down`, `left` and `right` cases of `UIAccessibilityScrollDirection` name the direction of the scrolling action. When VoiceOver finishes reading a `causesPageTurn` element, it calls `accessibilityScroll(_:)` with `next`. ([Apple: Use VoiceOver gestures on iPhone](https://support.apple.com/guide/iphone/use-voiceover-gestures-iph3e2e2281/ios), [Apple: UIAccessibilityScrollDirection](https://developer.apple.com/documentation/uikit/uiaccessibilityscrolldirection), [Apple: causesPageTurn](https://developer.apple.com/documentation/uikit/uiaccessibilitytraits/causespageturn), checked 2026-12-01)
- **Book gap:** In SwiftUI, `accessibilityScrollAction(_:)` adds an accessibility scroll action whose handler receives the `Edge`, and `AccessibilityNotification.PageScrolled` (iOS 17) posts the new position. ([Apple: accessibilityScrollAction(_:)](https://developer.apple.com/documentation/swiftui/view/accessibilityscrollaction(_:)), [Apple: AccessibilityNotification.PageScrolled](https://developer.apple.com/documentation/accessibility/accessibilitynotification/pagescrolled), checked 2026-12-01)

## Related

- [UIAccessibilityReadingContent](uiaccessibilityreadingcontent.md): custom long-form reading views, which use the same page turn
- [UIAccessibilityAction](uiaccessibilityaction.md): `accessibilityScroll` among the other system action overrides
- [UIAccessibility notifications](uiaccessibility-notifications.md): `.pageScrolled` in the full catalog
- [VoiceOver gestures](voiceover-gestures.md): the three-finger swipes and read-all
- [Accessibility traits](accessibility-traits.md): the trait list, and assigning versus adding traits
- [UIAccessibilityCustomRotor](uiaccessibilitycustomrotor.md): the rotor search direction that the scroll direction resembles
- [Accessible navigation](accessible-navigation.md): scrolling as one of the three navigation APIs
- [Screen and layout change notifications](screen-change-notifications.md): telling VoiceOver that the screen or the layout changed
- [Custom accessibility actions](custom-accessibility-actions.md): named actions that give VoiceOver and Switch Control users the shortcuts touch users get
