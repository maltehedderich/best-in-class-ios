import SwiftUI

@main
struct TripPlannerApp: App {
    var body: some Scene {
        WindowGroup {
            RootView()
        }
        WindowGroup("Trip", for: Trip.self) { $trip in
            if let trip {
                TripDetailView(trip: trip)
            }
        }
    }
}

struct Trip: Identifiable, Hashable, Codable {
    let id: UUID
    var name: String
    var startDate: Date
    var coverImageData: Data?
    var stops: [Stop]
}

final class AppState: ObservableObject {
    static let shared = AppState()

    @Published var trips: [Trip] = TripStore.load()
    @Published var selectedTripID: Trip.ID?
    @Published var isEditingItinerary = false
    @Published var usesMetricUnits = Locale.current.measurementSystem == .metric
}

struct RootView: View {
    @ObservedObject private var state = AppState.shared

    var body: some View {
        if UIDevice.current.userInterfaceIdiom == .pad {
            NavigationSplitView {
                TripList()
            } detail: {
                if let id = state.selectedTripID, let trip = state.trips.first(where: { $0.id == id }) {
                    TripDetailView(trip: trip)
                } else {
                    Text("Select a trip")
                }
            }
        } else {
            NavigationStack { TripList() }
        }
    }
}

struct TripList: View {
    @ObservedObject private var state = AppState.shared
    @Environment(\.openWindow) private var openWindow

    var body: some View {
        List(state.trips, selection: $state.selectedTripID) { trip in
            Text(trip.name)
                .contextMenu {
                    Button("Open in New Window", systemImage: "macwindow.badge.plus") {
                        openWindow(value: trip)
                    }
                    Button("Delete", role: .destructive) {
                        state.trips.removeAll { $0.id == trip.id }
                    }
                }
        }
    }
}

struct TripDetailView: View {
    let trip: Trip
    @ObservedObject private var state = AppState.shared
    @State private var showingPhotoPicker = false

    var body: some View {
        ScrollView {
            CoverImageView(data: trip.coverImageData)
                .onTapGesture { showingPhotoPicker = true }
            Text(trip.name).font(.largeTitle)
            ForEach(trip.stops) { stop in
                StopRow(stop: stop, metric: state.usesMetricUnits)
            }
        }
        .toolbar {
            Button(state.isEditingItinerary ? "Done" : "Edit") {
                state.isEditingItinerary.toggle()
            }
        }
    }
}
