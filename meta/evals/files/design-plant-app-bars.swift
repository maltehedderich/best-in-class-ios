// PlantPal: root tabs plus the two main screens.

import SwiftUI

@main
struct PlantPalApp: App {
    init() {
        // Brand look: solid green tab bar everywhere.
        let appearance = UITabBarAppearance()
        appearance.configureWithOpaqueBackground()
        appearance.backgroundColor = UIColor(named: "LeafGreen")
        UITabBar.appearance().standardAppearance = appearance
        UITabBar.appearance().scrollEdgeAppearance = appearance
    }

    var body: some Scene {
        WindowGroup { RootView().environmentObject(Session.shared) }
    }
}

struct RootView: View {
    @EnvironmentObject var session: Session
    @StateObject private var shop = ShopModel()

    var body: some View {
        TabView {
            PlantsView()
                .tabItem { Label("Plants", systemImage: "leaf") }
            ScheduleView()
                .tabItem { Text("Schedule") }
            if session.isPremium {
                DiagnoseView()
                    .tabItem { Label("Diagnose", systemImage: "stethoscope") }
            }
            ShopView()
                .tabItem { Label("Shop", systemImage: "cart") }
                .badge(shop.newArrivalsCount)        // marketing wants this to drive shop visits
            CommunityView()
                .tabItem { Label("Community", systemImage: "person.3") }
            SettingsView()
                .tabItem { Label("Settings", systemImage: "gearshape") }
        }
    }
}

struct PlantsView: View {
    @State private var query = ""
    @StateObject private var model = PlantsModel()

    var body: some View {
        NavigationStack {
            List(model.filtered(by: query)) { plant in
                NavigationLink(value: plant) { PlantRow(plant: plant) }
            }
            .navigationTitle("My Plants")
            .searchable(text: $query, prompt: "Search plants")
            .navigationDestination(for: Plant.self) { PlantDetailView(plant: $0) }
            .toolbar {
                ToolbarItem(placement: .topBarTrailing) { Button("Sort") { model.cycleSort() } }
                ToolbarItem(placement: .topBarTrailing) {
                    Button { model.showAdd = true } label: { Image(systemName: "plus") }
                }
                ToolbarItem(placement: .topBarTrailing) {
                    Button { model.showFilters = true } label: { Image(systemName: "line.3.horizontal.decrease") }
                }
                ToolbarItem(placement: .topBarTrailing) {
                    Button { model.exportCSV() } label: { Image(systemName: "square.and.arrow.up") }
                }
                ToolbarItem(placement: .topBarTrailing) { Button("Select") { model.isSelecting.toggle() } }
            }
        }
    }
}

struct PlantDetailView: View {
    let plant: Plant

    var body: some View {
        ScrollView { PlantCareCard(plant: plant) }
            .navigationTitle(plant.nickname)
            .toolbar {
                // Watering is the #1 action, so it sits next to the back button.
                ToolbarItem(placement: .topBarLeading) { Button("Water") { plant.logWatering() } }
                ToolbarItemGroup(placement: .bottomBar) {
                    Button("Fertilize") { plant.logFertilizing() }
                    Spacer()
                    Button("Repot") { plant.logRepotting() }
                    Spacer()
                    Button("Add Photo") { plant.addPhoto() }
                }
            }
    }
}
