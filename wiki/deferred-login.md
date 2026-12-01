---
type: topic
title: Deferring sign-up and login
summary: "Let people use the app, or part of it, before you ask them to create an account or sign in."
aliases: [guest mode, login wall, defer sign-up, sign in later]
domains: [ux]
frameworks: []
platforms: [iphone, ipad]
sources: [ux-onboarding pp.625-627, design-scattering pp.421-422]
currency: unchecked
status: draft
last_reviewed: 2026-11-30
---

# Deferring sign-up and login

Many apps have accounts, and many make people sign up before they can see anything; the author has run into a required sign-up in several apps he only wanted to try [@ux-onboarding p.625]. The book's advice is to let people in first. Use this page when an app has any account, sign-in or sign-up step, and you are deciding where it goes in the first run.

## Rules

- If you can, don't make people sign in before they have seen what the app does well. [@ux-onboarding p.625]
- Let people into the app, or let them try parts of it, without first committing to one more login they must create, remember and maintain. [@ux-onboarding p.625]
- If the app has any sign-up at all → defer it, so people can use the app without one. The book advises this path in general. [@design-scattering p.422]
- Decide this early, while you sketch the opening flow: draw the splash, the sign-up and the subscription screens side by side and picture each in the finished app. [@design-scattering p.421]
- Choose the opening flow that brings the app's main value to people fastest. For MiniStocks that means no sign-up up front, a splash that shows as little as possible, and monetization only once the app has proven its value. [@design-scattering pp.421-422]

## How it works

Some apps enforce sign-up before people get in and some don't [@ux-onboarding p.625]. The book's test is a question for yourself: would you be more likely to try a service, and perhaps subscribe, if you could use it first without any sign-up flow [@ux-onboarding p.625]?

Deferring sign-up is one of three choices the book makes together for MiniStocks, next to a minimal splash and a late paywall; together they form the app's flow [@design-scattering p.422]. How much say you have in such choices depends on whether the app is a personal project or a team's, but the goal of finding the flow that fits the app stays the same [@design-scattering p.422].

## Examples

- **Spotify:** the first screen offers "Sign up free" and Continue with Google, Facebook or Apple. [@ux-onboarding p.625]
- **Calendly:** sign-up runs in a Safari web view that asks for an email address to get started. [@ux-onboarding p.625]
- **A learning app:** asks people to log in to personalize the experience and track progress, with a Skip button and Continue with Apple. [@ux-onboarding p.625]
- **MiniStocks, the sign-up sketch:** email, Apple sign-in, a password field, a terms checkbox and Submit, drawn next to the splash and subscription options; the book then decides to defer it. [@design-scattering pp.421-422]

## Pitfalls

- **Not in the book:** how to build the guest mode: what to keep on the device before an account exists, how to move it into the account at sign-up, and which features to hold back until then. [@ux-onboarding p.625]
- **Not in the book:** where in the app to ask for the account once people are in; the chapter stops at "defer it". [@ux-onboarding p.625; @design-scattering p.422]

## How to test

- Look at your first screens as a newcomer and ask whether you would try the app, and maybe pay for it, if you could start without signing up. [@ux-onboarding p.625]
- Picture each opening-flow sketch as the real app and ask which one feels better. [@design-scattering p.421]

## Related

- [Onboarding](onboarding.md): what the first screens should show instead of a sign-up demand
- [When to show the paywall](paywall-timing.md): the same principle for pricing, shown after the app proves its value
- [Sketching flows at low fidelity](flow-sketching.md): where the sign-up decision is made, with the splash and subscription sketches
- [Build the first-run experience](first-run-experience.md): login in order with launch, onboarding and the paywall
