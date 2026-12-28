# What the Logos taxonomy is for (testable goals)

The taxonomy (config/ontology/) is the controlled vocabulary of node classes, edge predicates, facet axes and qualifiers for a Bible knowledge graph. It succeeds only if it serves these goals, each of which can be tested:

G1 Signal: every tag and edge carries real, evidence-backed information. No vague edges (relatedTo), no tag that almost every node would get, no edge whose meaning two readers would disagree on.
G2 AI-operable: an LLM given only the term definitions picks the right term for a case consistently; inverses, domain and range let an agent build a query mechanically; terms are unambiguous and non-overlapping.
G3 Graph-ready: the vocabulary maps cleanly to RDF/SKOS and to a property graph with no loss; IDs are stable; layers (text, language, world of the text, literary classification, interpretation and theology, application) stay separate.
G4 Better than keyword search: on real questions, taxonomy- or graph-aided retrieval beats plain keyword search (synonyms, concept questions, cross-language, "who/where/when" questions), and it says "no supported answer" when there is none.
G5 Interoperable: scholars' own schemes and outside datasets (Theographic, OpenBible, STEPBible, Louw-Nida, CIDOC-CRM) map in without changing the core.
G6 Honest: it keeps facts apart from claims (a name vs which person it means; an editorial cross-reference vs an allusion; an event vs one chronology's date), scopes doctrine by tradition with no default tradition (Scripture first, Nicene core), and treats modern application (for example AI governance) as prudential, not as a biblical command.
