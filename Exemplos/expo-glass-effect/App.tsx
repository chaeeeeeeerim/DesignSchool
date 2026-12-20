// DesignSchool - exemplo expo-glass-effect (trecho ilustrativo)
// Requer: npx expo install expo-glass-effect expo-blur
// Liquid Glass nativo só no iOS 26+; Android/web usam BlurView.
import React from 'react';
import { Platform, StyleSheet, Text, View } from 'react-native';
import { BlurView } from 'expo-blur';
import {
  GlassContainer,
  GlassView,
  isGlassEffectAPIAvailable,
  isLiquidGlassAvailable,
} from 'expo-glass-effect';

const hasLiquidGlass =
  Platform.OS === 'ios' &&
  isLiquidGlassAvailable() &&
  isGlassEffectAPIAvailable();

function GlassPill({ children }: { children: React.ReactNode }) {
  if (hasLiquidGlass) {
    return (
      <GlassView style={styles.pill} glassEffectStyle="regular" isInteractive>
        {children}
      </GlassView>
    );
  }
  // Fallback desenhado de proposito: vidro fosco com blur.
  return (
    <BlurView intensity={40} tint="light" style={[styles.pill, styles.fallback]}>
      {children}
    </BlurView>
  );
}

export default function App() {
  return (
    <View style={styles.screen}>
      <Text style={styles.title}>Liquid Glass</Text>
      <Text style={styles.lead}>
        {hasLiquidGlass
          ? 'Material nativo do iOS 26 ativo.'
          : 'Fallback de blur (Android, web ou iOS antigo).'}
      </Text>
      {hasLiquidGlass ? (
        <GlassContainer spacing={12} style={styles.row}>
          <GlassPill><Text style={styles.label}>Início</Text></GlassPill>
          <GlassPill><Text style={styles.label}>Buscar</Text></GlassPill>
          <GlassPill><Text style={styles.label}>Perfil</Text></GlassPill>
        </GlassContainer>
      ) : (
        <View style={styles.row}>
          <GlassPill><Text style={styles.label}>Início</Text></GlassPill>
          <GlassPill><Text style={styles.label}>Buscar</Text></GlassPill>
          <GlassPill><Text style={styles.label}>Perfil</Text></GlassPill>
        </View>
      )}
    </View>
  );
}

const styles = StyleSheet.create({
  screen: { flex: 1, padding: 24, justifyContent: 'center', backgroundColor: '#ffd6e8' },
  title: { fontSize: 32, fontWeight: '700', marginBottom: 8 },
  lead: { fontSize: 16, marginBottom: 28, color: 'rgba(20,20,25,0.72)' },
  row: { flexDirection: 'row', gap: 12 },
  pill: {
    paddingVertical: 12,
    paddingHorizontal: 20,
    borderRadius: 999,
    overflow: 'hidden',
  },
  fallback: {
    backgroundColor: 'rgba(255,255,255,0.35)',
    borderWidth: 1,
    borderColor: 'rgba(255,255,255,0.45)',
  },
  label: { fontSize: 15, fontWeight: '600' },
});
