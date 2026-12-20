// DesignSchool — React Native / Expo.
// Liquid Glass de verdade so no iOS 26+ (expo-glass-effect); fora dele,
// BlurView. Instale: npx expo install expo-glass-effect expo-blur
import React from "react";
import { Platform, Pressable, StyleSheet, Text, View } from "react-native";
import { BlurView } from "expo-blur";

let GlassView: any = null;
let vidroDisponivel = false;
try {
  const glass = require("expo-glass-effect");
  GlassView = glass.GlassView;
  vidroDisponivel =
    Platform.OS === "ios" &&
    glass.isLiquidGlassAvailable() &&
    glass.isGlassEffectAPIAvailable();
} catch {
  vidroDisponivel = false;
}

export const tokens = {
  fundo: "#FFF0F6", superficie: "#FFFFFF", texto: "#7A2E4D",
  acento: "#FF5C9E", raio: 28,
};

export function Botao({ titulo, aoPressionar }: {
  titulo: string; aoPressionar: () => void;
}) {
  return (
    <Pressable
      onPress={aoPressionar}
      style={({ pressed }) => [
        estilos.botao, pressed && { transform: [{ scale: 0.98 }] },
      ]}
      accessibilityRole="button"
    >
      <Text style={estilos.botaoTexto}>{titulo}</Text>
    </Pressable>
  );
}

export function Card({ children }: { children: React.ReactNode }) {
  return <View style={estilos.card}>{children}</View>;
}

export function BarraDeVidro({ children }: { children: React.ReactNode }) {
  if (vidroDisponivel && GlassView) {
    return (
      <GlassView style={estilos.barra} glassEffectStyle="regular">
        {children}
      </GlassView>
    );
  }
  return (
    <BlurView intensity={40} tint="light" style={estilos.barra}>
      {children}
    </BlurView>
  );
}

const estilos = StyleSheet.create({
  botao: {
    height: 48, paddingHorizontal: 24, borderRadius: 999,
    backgroundColor: tokens.acento, alignItems: "center",
    justifyContent: "center",
  },
  botaoTexto: { color: "#FFFFFF", fontSize: 16, fontWeight: "700" },
  card: {
    backgroundColor: tokens.superficie, borderRadius: tokens.raio,
    padding: 20,
  },
  barra: {
    position: "absolute", left: 16, right: 16, bottom: 16, height: 64,
    borderRadius: 999, flexDirection: "row", alignItems: "center",
    justifyContent: "space-around", overflow: "hidden",
    borderWidth: 1, borderColor: "rgba(255,255,255,0.5)",
  },
});
