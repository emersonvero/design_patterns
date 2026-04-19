# Exercício — Sistema de Transporte

Você trabalha numa **empresa de logística**. Ela entrega encomendas usando diferentes meios de transporte dependendo da região.

## Regras

- `EntregaUrbana` usa `Moto` — rápida, para curtas distâncias
- `EntregaInterestadual` usa `Caminhao` — grande, para longas distâncias
- `EntregaInternacional` usa `Aviao` — cara, para outros países

## Cada veículo deve saber

- `velocidade_media()` → retorna a velocidade em km/h
- `custo_por_km()` → retorna o custo em R$
- `calcular_entrega(distancia_km)` → calcula o tempo e custo total e imprime

## A empresa deve

- Ter um factory method `criar_veiculo()`
- Ter um método `realizar_entrega(distancia_km)` que usa o veículo sem saber qual é
- Imprimir qual tipo de entrega está sendo feita

## Saída esperada

```
=== Entrega Urbana ===
Veículo: Moto
Distância: 10 km
Tempo estimado: 0.17h
Custo total: R$ 15.00

=== Entrega Internacional ===
Veículo: Avião
Distância: 8000 km
Tempo estimado: 10.0h
Custo total: R$ 24000.00
```
