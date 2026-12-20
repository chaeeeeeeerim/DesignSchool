// DesignSchool — Jetpack Compose (Material 3).
package designschool.componentes

import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp

@Composable
fun BotaoPrimario(texto: String, aoClicar: () -> Unit) {
    Button(onClick = aoClicar, modifier = Modifier.height(48.dp)) {
        Text(texto)
    }
}

@Composable
fun Cartao(titulo: String, apoio: String) {
    Card(modifier = Modifier.fillMaxWidth()) {
        Column(Modifier.padding(20.dp)) {
            Text(titulo, style = MaterialTheme.typography.titleLarge)
            Spacer(Modifier.height(6.dp))
            Text(apoio, style = MaterialTheme.typography.bodyMedium)
        }
    }
}

@Composable
fun BarraInferior(itens: List<String>, ativo: Int, aoEscolher: (Int) -> Unit) {
    NavigationBar {
        itens.forEachIndexed { indice, rotulo ->
            NavigationBarItem(
                selected = indice == ativo,
                onClick = { aoEscolher(indice) },
                icon = { Text(rotulo.take(1)) },
                label = { Text(rotulo) }
            )
        }
    }
}
