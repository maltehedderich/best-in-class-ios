// DrinkDetailView.swift, CoffeeTabBar.swift — coffee ordering app (SwiftUI)

import SwiftUI

struct DrinkDetailView: View {
    let drink: Drink
    @State private var zoom: CGFloat = 1.0
    @State private var isFavorite = false
    @State private var extraShot = false
    @EnvironmentObject private var cart: Cart

    var body: some View {
        ScrollView {
            VStack(spacing: 20) {
                // Hero photo, pinch to zoom
                Image(drink.photoName)
                    .resizable()
                    .scaledToFit()
                    .scaleEffect(zoom)
                    .gesture(MagnificationGesture().onChanged { zoom = min(max($0, 1), 4) })
                    .accessibility(label: Text("Photo of \(drink.name)"))

                Image("bean-divider")
                    .accessibilityHidden(true)

                // Big tappable card
                ZStack {
                    Image(drink.cardBackground)
                        .resizable()
                    Color.black.opacity(0.35)
                    VStack(spacing: 4) {
                        Text("Add to Order")
                            .font(.title.bold())
                        Text(drink.name)
                            .font(.headline)
                    }
                    .foregroundStyle(.white)
                }
                .frame(height: 160)
                .clipShape(RoundedRectangle(cornerRadius: 12))
                .onTapGesture { cart.add(drink, extraShot: extraShot) }

                Toggle("Extra shot (+$0.80)", isOn: $extraShot)

                Button {
                    isFavorite.toggle()
                } label: {
                    Label(isFavorite ? "Remove from Favorites" : "Add to Favorites",
                          systemImage: isFavorite ? "heart.fill" : "heart")
                }

                Text("Caffeine by size")
                    .font(.headline)
                    .accessibilityAddTraits(.isHeader)

                // Drawn bars: Small / Medium / Large, caffeine in mg
                Canvas { ctx, size in
                    for (i, mg) in drink.caffeineBySize.enumerated() {
                        let width = size.width * CGFloat(mg) / 300
                        let rect = CGRect(x: 0, y: CGFloat(i) * 36, width: width, height: 28)
                        ctx.fill(Path(roundedRect: rect, cornerRadius: 6), with: .color(.brown))
                        ctx.draw(Text("\(mg) mg").font(.caption.bold()),
                                 at: CGPoint(x: rect.maxX - 30, y: rect.midY))
                    }
                }
                .frame(height: 110)
            }
            .padding()
        }
        .safeAreaInset(edge: .bottom) { CoffeeTabBar() }
    }
}

struct CoffeeTabBar: View {
    @State private var selected = 0
    private let tabs = [("cup.and.saucer.fill", "Menu"), ("bag.fill", "Order"),
                        ("star.fill", "Rewards"), ("person.fill", "Account")]

    var body: some View {
        HStack(spacing: 28) {
            ForEach(tabs.indices, id: \.self) { i in
                Button {
                    selected = i
                } label: {
                    Image(systemName: tabs[i].0)
                        .font(.title2)
                        .foregroundStyle(selected == i ? Color.brown : Color.secondary)
                }
                .accessibilityLabel(tabs[i].1)
            }
        }
        .padding(.vertical, 10)
        .padding(.horizontal, 24)
        .background(Capsule().fill(.regularMaterial))
    }
}
