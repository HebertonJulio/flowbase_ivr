# Documentação do Genesys Composer

Esta pasta guarda as fontes usadas pela área dedicada ao Genesys Composer no portal.

## Como adicionar os documentos

Coloque os arquivos PDF diretamente nesta pasta:

```text
documentation/
└── genesys_composer/
    ├── README.md
    ├── manual-principal.pdf
    └── guia-de-referencia.pdf
```

Use nomes descritivos, em letras minúsculas e separados por hífen. Quando houver versões diferentes, inclua a versão ou o ano no nome, por exemplo:

```text
genesys-composer-reference-8.1.pdf
genesys-composer-administration-2026.pdf
```

Os PDFs não são publicados automaticamente. Para disponibilizar um novo documento na biblioteca do portal, ele também deve ser cadastrado em `data/genesys.py`. Esse controle evita expor acidentalmente arquivos adicionados à pasta.

## Cobertura atual

A trilha atual foi construída a partir das 1.533 páginas dos três documentos cadastrados. Ela apresenta os conceitos principais e informa as faixas de páginas usadas em cada módulo; os PDFs permanecem disponíveis para propriedades, tabelas e procedimentos detalhados.
