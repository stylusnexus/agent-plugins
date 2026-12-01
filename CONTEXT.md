# Marketplace

How skills are packaged and offered through this repository.

## Terms

### Pack

A set of markdown skills kept in this repository and installed as one plugin.

Avoid: bundle, collection

### Tool plugin

A plugin that ships executable code and is kept in its own repository. The marketplace points to it.

Avoid: pack (a pack lives in this repository)

### Planned

A pack or tool plugin that people cannot install yet.

Avoid: candidate

### Shipped

A pack or tool plugin that people can install from the marketplace as it is on `main`. An npm release is not required.

Avoid: published (it can be read as "released to npm")

## Relationships

- The **marketplace** lists many **Packs** and **Tool plugins**.
- Each **Pack** or **Tool plugin** is either **Planned** or **Shipped**.
