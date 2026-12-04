# A/B numa impressão só (Charizard, 04/11)

Só quando o autor pedir um A/B.

- Duplique o `<object>` no `3D/3dmodel.model` com id novo e UUIDs trocados, mais um `<item>` deslocado.
- No `model_settings.config`, duplique o `<object>`, o `<model_instance>` e o `<assemble_item>`. Dê nomes "A_..." e "B_..." e ponha a chave testada como `<metadata key="..." value="..."/>` dentro de cada objeto.
- Fatie com `--arrange`. Pela coordenada y do `<item>`, diga qual cópia fica atrás (y maior) e qual na frente.
- Confira no G-code que a diferença existe: por exemplo, a altura do último `; FEATURE: Support` de cada `unique label id`.
- Cuidado: alguns 3MF misturam CRLF; use regex com `\r?\n`.
- Antes, confira se a peça tem a característica que o teste mede. O Charizard deitado só tinha suporte até 1,7 mm.
