// DesignSchool — componentes React + TypeScript.
// Importe estilos.css e troque as variaveis pelos tokens do estilo.
import React from "react";
import "./estilos.css";

type BotaoProps = React.ButtonHTMLAttributes<HTMLButtonElement> & {
  variante?: "primario" | "secundario";
};

export function Botao({ variante = "primario", className = "", ...resto }: BotaoProps) {
  return (
    <button
      className={`ds-botao ${variante === "secundario" ? "ds-botao--secundario" : ""} ${className}`}
      {...resto}
    />
  );
}

export function Card({ children }: { children: React.ReactNode }) {
  return <section className="ds-card">{children}</section>;
}

export function Chip({
  ativo, children, ...resto
}: { ativo?: boolean } & React.ButtonHTMLAttributes<HTMLButtonElement>) {
  return (
    <button className="ds-chip" aria-pressed={Boolean(ativo)} {...resto}>
      {children}
    </button>
  );
}

export function Campo({
  rotulo, ...resto
}: { rotulo: string } & React.InputHTMLAttributes<HTMLInputElement>) {
  return (
    <label className="ds-campo">
      {rotulo}
      <input {...resto} />
    </label>
  );
}

export function BarraInferior({
  itens, ativo, aoEscolher,
}: {
  itens: string[];
  ativo: string;
  aoEscolher: (item: string) => void;
}) {
  return (
    <nav className="ds-barra" aria-label="Principal">
      {itens.map((item) => (
        <button
          key={item}
          aria-current={item === ativo ? "page" : undefined}
          onClick={() => aoEscolher(item)}
        >
          {item}
        </button>
      ))}
    </nav>
  );
}
