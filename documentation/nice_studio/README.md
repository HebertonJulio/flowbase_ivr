# Documentação do NICE CXone Studio

Esta pasta mantém o índice de pesquisa das fontes oficiais usadas para revisar e
expandir a área de NICE CXone Studio no FlowBase.

## Arquivos

- `catalog.json`: metadados verificáveis de cada página oficial, incluindo títulos,
  seções, contagem de palavras, links, status da tradução e hash do conteúdo.
- `assets.json`: inventário de imagens, pacotes de exemplo e demais recursos
  auxiliares publicados sob a área de Studio.
- `TOPIC_MAP.md`: índice navegável de todas as páginas por área.
- `COVERAGE.md`: relatório da coleta, disponibilidade dos idiomas e eventuais falhas.
- `STUDY_NOTES.md`: síntese do que deve orientar futuras expansões do FlowBase.
- `LAYOUT_GUIDELINES.md`: padrão interno de coordenadas para manter os
  mini-scripts gerados compactos e visualmente legíveis no Desktop Studio.
- `reference_documents/studio_actions_reference.pdf`: referência suplementar
  fornecida para futuras gerações de scripts, com IDs de actions, comportamentos
  e regras de construção. O arquivo fica preservado sem ser incorporado
  automaticamente ao conteúdo publicado.

O texto integral das páginas é processado para gerar os metadados, mas não é
republicado aqui. A documentação da NICE continua sendo a fonte canônica.

## Escopo

O catálogo cobre todas as páginas HTML presentes no sitemap oficial sob:

```text
https://help.nicecxone.com/content/studio/
```

Para cada página, o coletor consulta a versão em português brasileiro e a
correspondente em inglês. A versão inglesa deve ser usada para confirmar assuntos
que tenham aviso de tradução desatualizada.

## Atualizar

Na raiz do projeto, execute:

```powershell
python scripts/build_nice_studio_reference.py
```

Use `--refresh` para reprocessar páginas já catalogadas:

```powershell
python scripts/build_nice_studio_reference.py --refresh
```

O script usa a dependência `requests` do projeto e pode retomar uma coleta
interrompida por meio de `catalog.partial.json`.
