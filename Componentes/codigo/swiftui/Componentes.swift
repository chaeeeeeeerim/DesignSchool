// DesignSchool — SwiftUI (Apple Design / Liquid Glass).
// No iOS 26+, .glassEffect e o material nativo; antes, material do sistema.
import SwiftUI

struct BotaoPrimario: View {
    let titulo: String
    var acao: () -> Void
    var body: some View {
        Button(titulo, action: acao)
            .font(.headline)
            .frame(maxWidth: .infinity, minHeight: 50)
            .background(Color.accentColor, in: RoundedRectangle(cornerRadius: 14))
            .foregroundStyle(.white)
    }
}

struct Cartao<Conteudo: View>: View {
    @ViewBuilder var conteudo: Conteudo
    var body: some View {
        conteudo
            .padding(20)
            .background(.background.secondary,
                        in: RoundedRectangle(cornerRadius: 18))
    }
}

struct BarraDeVidro: View {
    var body: some View {
        HStack {
            Label("Inicio", systemImage: "house.fill")
            Spacer()
            Label("Buscar", systemImage: "magnifyingglass")
            Spacer()
            Label("Perfil", systemImage: "person.fill")
        }
        .font(.caption.bold())
        .padding(.horizontal, 24)
        .frame(height: 64)
        .background(.ultraThinMaterial, in: Capsule())
        .padding(.horizontal, 16)
    }
}
