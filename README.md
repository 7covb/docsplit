# docsplit

**Keep your project's documentation in focused, living markdown files.**

*[Leer en español](#en-español)*

Docsplit Memory helps Claude document a software project by topic and keep those documents up to date, so you or anyone else can pick the work up where it was left.

## What it creates

One folder, `docs/project/`, with a document for each question:

| Document | What it holds |
|---|---|
| Analysis | Stack, structure, current state and risks |
| Architecture | Components, main flows and data model, with diagrams |
| Environments | How to set up, run, test and deploy the project |
| Bugs | Open and fixed bugs, with cause, fix and how the fix was verified |
| Progress | Done, in progress, pending and blocked, with priorities |
| Decisions | Why one option was chosen over another |
| Domain | Comparison with similar products, only after a research |

## How to use it

Ask in plain words, in any language:

- "Document this project."
- "What is pending?"
- "Update the docs, I just fixed the login bug."
- "Compare my plan with similar products. What is missing?"
- "Audit the docs against the code."

Not sure where to start? Ask **"What can docsplit do?"** and Claude explains the modes and recommends the next step for your project.

### The modes: what, when and why

| Mode | What it does | When to use it | Why | Changes files? |
|---|---|---|---|---|
| init | Studies the project and creates the documents | Once, at the start or when you receive a project | Nobody has to work it out again from zero | Yes |
| sync | Updates only what changed | After a fix, a new feature or a change in how it runs | The docs don't fall behind the code | Yes |
| status | Summarizes pending work and open bugs | When you come back to the project or plan the day | You know where things stand in seconds | No |
| research | Compares your plan with similar products | Before building or launching | You find what is missing while it is cheap to add | Only its own document, until you approve |
| audit | Checks the documents against the code | Before a delivery, or after a long pause | Docs get old and can be wrong | Asks before fixing |

**A typical project:** init on the first day, research while planning, sync after each important change, status when you come back, and audit before you deliver.

**Tip:** Claude doesn't always look at the documents by itself. Start with "check the project docs first" when it matters.

## What you can expect

- **It says how it knows.** Each fact shows whether it was run, read in a file, inferred or only proposed.
- **Fixed is not verified.** A bug counts as verified only when there is proof.
- **It asks first.** It doesn't run your tests, builds or start scripts without your permission, and it never deploys to check the docs.
- **It keeps secrets out.** It writes the names of your variables, never their values, and doesn't open the files where you keep them. Review the documents before sharing them: this is a safety net, not a guarantee.
- **Your docs are as public as your project.** Open security problems are written without details by default. If your project is public, review the folder before you publish it.

## Data and privacy

This section is the plugin's privacy policy.

- **What it reads:** the files and version history of the project you use it in.
- **What it writes:** markdown documents in `docs/project/`, and nothing outside that folder. They are yours to read, edit or delete.
- **What it doesn't use:** Claude's memory or your past chats. It is told not to record names, emails or other personal data.
- **What the author receives:** nothing. There is no server, telemetry or account, so no data is collected, shared or kept.
- **Web:** only the research mode searches the web, with the search built into Claude.

## Support

- **Questions and bugs:** [open an issue](https://github.com/7covb/docsplit/issues).
- **Security problems:** open an issue titled "Security" without the details, and ask for a private contact.

**Troubleshooting**

- *Claude doesn't use it:* mention docsplit by name, for example "use docsplit to document this project".
- *The docs are out of date:* ask for a sync, or for an audit to find what no longer matches.
- *You want to stop using it:* remove the plugin and delete the folder if you don't need it.

## What it is not

It doesn't replace formal technical, infrastructure or security documentation. A person should review what it writes, especially on critical projects.

## En español

**Docsplit Memory** ayuda a Claude a documentar tu proyecto de software por temas y a mantener esos documentos al día, para que tú u otra persona puedan retomar el trabajo donde quedó.

### Qué crea

Una sola carpeta, `docs/project/`, con un documento por tema: análisis, arquitectura con diagramas, cómo correr el proyecto, bugs, progreso y decisiones. Si pides una investigación, agrega una comparación con productos similares.

### Cómo usarlo

Pídelo con tus palabras:

- "Documenta este proyecto."
- "¿Qué está pendiente?"
- "Actualiza los documentos, acabo de arreglar el login."
- "Compara mi plan con productos similares. ¿Qué le falta?"
- "Audita los documentos contra el código."

¿No sabes por dónde partir? Pregunta **"¿Qué puede hacer docsplit?"** y Claude te explica los modos y te recomienda el siguiente paso.

### Los modos: qué hacen, cuándo y por qué

| Modo | Qué hace | Cuándo usarlo | Por qué |
|---|---|---|---|
| init | Estudia el proyecto y crea los documentos | Una vez, al partir o al recibir un proyecto | Nadie tiene que descifrarlo de nuevo |
| sync | Actualiza solo lo que cambió | Después de un arreglo o una función nueva | Los documentos no se quedan atrás |
| status | Resume pendientes y bugs, sin cambiar nada | Al retomar el proyecto o planificar el día | Sabes en segundos en qué estás |
| research | Compara tu plan con productos similares | Antes de construir o lanzar | Descubres qué falta cuando aún es barato agregarlo |
| audit | Revisa los documentos contra el código | Antes de una entrega o tras una pausa larga | Los documentos envejecen y pueden tener errores |

**En un proyecto típico:** init el primer día, research al planificar, sync después de cada cambio importante, status al retomar y audit antes de entregar.

**Consejo:** Claude no siempre revisa los documentos por su cuenta. Cuando sea importante, parte con "revisa primero los documentos del proyecto".

### Qué esperar

- Dice cómo sabe cada dato, y no da un arreglo por verificado sin pruebas.
- Pide permiso antes de ejecutar algo de tu proyecto.
- Anota los nombres de tus variables, nunca sus valores.
- Escribe solo en `docs/project/`. El autor no recibe ningún dato.
- Tus documentos son tan públicos como tu proyecto: revísalos antes de publicarlos.

No reemplaza la documentación técnica formal, y una persona debería revisar lo que escribe.

## License

MIT
