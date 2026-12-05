---
title: "LLM Wiki in Obsidian: Ohne das wird es Datenmüll"
source: "https://www.youtube.com/watch?v=7rXwA_1Ye5c"
author:
  - "[[Marc De Fanti]]"
published: 2026-08-05
created: 2026-12-05
description: "Ein KI-Agent braucht kein Plugin und keine Vektordatenbank — er kann Dateien lesen und schreiben. Genau darauf setzen zwei Konzepte auf: Andrej Karpathys LLM-Wiki und Googles Open Knowledge Format. In"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=7rXwA_1Ye5c)

Ein KI-Agent braucht kein Plugin und keine Vektordatenbank — er kann Dateien lesen und schreiben. Genau darauf setzen zwei Konzepte auf: Andrej Karpathys LLM-Wiki und Googles Open Knowledge Format. In diesem Video baue ich beides live in Obsidian auf, zusammen mit Claude Code. Du siehst die drei Schichten RAW, Wiki und CLAUDE.md, wie der Agent aus Rohquellen verknüpfte Wiki-Seiten macht — und wo das Ganze an seine Grenzen stößt.  
  
KI Strategie Call: https://cal.com/marc-de-fanti-meogmj/15min  
  
Meine kostenlosen Templates: https://marcdefanti.de/freebies  
Instagram: https://www.instagram.com/marc.defanti  
LinkedIn: https://www.linkedin.com/in/marc-andreas-de-fanti-65ba48178  
  
⏱ KAPITEL  
0:00 - Obsidian als Wissensdatenbank für KI-Agenten  
0:42 - Karpathys LLM-Wiki: Warum RAG nicht reicht  
2:59 - Die drei Schichten und Googles OKF-Standard  
5:03 - Setup live: Vault, Terminal-Plugin, Claude Code  
7:46 - Wissen einlesen und die ehrlichen Nachteile  
  
\[Links & Ressourcen\]  
📄 Andrej Karpathy, LLM-Wiki (Gist): https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f  
💻 Google Open Knowledge Format, Spezifikation: https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md  
📰 Google Cloud Blog zu OKF: https://cloud.google.com/blog/products/data-analytics/how-the-open-knowledge-format-can-improve-data-sharing  
⬇️ Obsidian Download: https://obsidian.md  
  
Obsidian #ClaudeCode #SecondBrain #LLMWiki #OKF #Karpathy #Wissensmanagement #KIAgent #PKM #KIAutomatisierung

## Transcript

### Obsidian als Wissensdatenbank für KI-Agenten

**0:00** · Das hier sind unzählige Notizen und Verknüpfungen. Die schreibt mein KI-Agent und ich lege im Grunde einfach nur die Quellen rein. Was du hier siehst, ist Obsidian und im Kern ist das nichts weiter als ein Ordner mit Textdateien auf deiner Festplatte, die sich gegenseitig verlinken. Wir brauchen hier keine Cloud, keine Datenbank und auch kein Konto. Wir arbeiten nur mit Markdown-Dateien. Und genau das ist hier der Hebel. Ein KI-Agent braucht hier keine Schnittstelle und kein Plugin. Er kann hier einfach Dateien lesen und schreiben. Aber diese Fähigkeit bringt ja an sich erstmal nichts.

**0:28** · Wenn du einen Agenten einfach drauf losschreiben lässt, hast du hinterher keinen Wissensschatz, sondern einen Haufen an Dateien. Was fehlt, sind Regeln, wie er liest, was er wo ablegt, wann er eine bestehende Seite ändert und eine neue dazulegt. Und genau diese Struktur hat Andrej Karpathy für uns aufgeschrieben.

### Karpathys LLM-Wiki: Warum RAG nicht reicht

**0:47** · Karpathy ist sowas wie der Godfather der KI-Szene.

**0:52** · Karpathys Vorschlag ist ein LLM-Wiki und in dieser Datei hat er alles High-Level beschrieben. Und sein Ausgangspunkt ist das, was wir heute unter RAG kennen: Retrieval Augmented Generation. Ich möchte dir kurz erklären, wo die Unterschiede zwischen einem RAG und seinem Wiki-Vorschlag liegen. RAG heißt, die KI sucht sich vor dem Antworten passende Schnipsel aus einer Datenbank und generiert dann die Antwort. Konkret läuft das so ab: Du hast eine Frage und ein System geht dann hin und prüft in einer Vektordatenbank nach ähnlichen Treffern.

**1:23** · Das ist in dem Fall unsere Schnipsel, die wir finden, nimmt diese Schnipseln und Treffer als Grundlage, damit die KI uns präzise Antworten generieren kann. Was Karpathy bei diesem Vorgehen nicht gefällt: Deine KI fängt bei jeder Frage wieder von Null an. Sie holt sich die Schnipsel, baut daraus eine Antwort und danach ist das Verständnis wieder weg. Also das gesammelte Wissen ist wieder weg.

**1:44** · Das ist nicht besonders effizient, weil die KI merkt sich dabei nicht, was als Antwort rausgekommen ist und macht diesen Schritt oder diese Arbeitsabläufe immer wieder, was dazu führt, dass Tokens verbrannt werden und das ist kein nachhaltiges Arbeiten ist. Was wir eigentlich haben wollen, ist das KI einmal die Arbeit macht, Wissen sich ansammelt, und wir sehr schnell auf dieses Wissen zurückgreifen können, ohne dass wir diese Schleife durchlaufen müssen, in einer Vektordatenbank Information abzurufen, die wir bereits abgerufen haben. Seinen Gegenvorschlag habe ich hier mal vereinfacht dargestellt.

**2:15** · Bei dem LLM Wiki haben wir eine Quelle, und die Quelle kann, ja, egal welche Form haben. Das könnten PDFs sein, das könnten Website Informationen sein, wie auch immer. Und wir machen die Denkarbeit einmal. Ja, also wir lassen erstmal aus dieser Quelle Wissen abstrahieren, und verknüpfen diese mit eventuell anderen Dateien. Also hier findet eine Verknüpfung statt, und legen die generierten Inhalte dann in Obsidian ab. Mit der Zeit wächst das Wissen in der Datenbank an.

**2:40** · Wenn wir Fragen haben, können wir das Wissen relativ gezielt ansteuern, ohne dass wir diesen gesamten Workflow durchlaufen müssen, für eine Frage, die wir bereits schon mal geklärt haben. Das heißt, du machst die Denkarbeit einmal, nämlich beim Einlesen, und was dabei rauskommt, bleibt quasi liegen, und wächst mit der Zeit an. Capacity beschreibt in seinem Konzept drei Schichten. Eine Cloud MD, ein Wiki, und Raw. In Raw legen wir alle unsere Dokumente rein. Zum Beispiel unsere Transkripte, unsere PDFs, unsere Originaldokumente.

### Die drei Schichten und Googles OKF-Standard

**3:11** · Die KI liest zwar von diesem Ordner, aber sie schreibt niemals rein. Das ist quasi die Wahrheit, an der alles andere gemessen wird. Dann haben wir das Wiki selbst. Das sind die Seiten, die die KI schreibt und pflegt.

**3:24** · Das Wiki besteht aus einer Indexdatei, und aus einer Logdatei. Indexdatei kann man sich quasi als Art Katalog vorstellen, in dem die Inhalte strukturiert sind. Und in der Logdatei können wir nachvollziehen, wann welche Änderung vorgenommen wurde. Mit Hilfe eines Agenten können wir in dem Wiki reinschreiben, aber auch Information aus dem Wiki rausziehen. Das ist die wichtigste Datei von allen. Da steht drin, wie dein Wiki aufgebaut ist, und was die KI tun soll, wenn heute eine neue Quelle reinkommt. Ohne die Datei hast du einen Chatbot. Mit dieser Datei hast du jemanden, der dein Wiki wirklich diszipliniert pflegt.

**3:56** · In seinem Konzept beschreibt Karpathy, dass es keine richtige Ordnerstruktur gibt. Er schreibt selbst, das Dokument sei bewusst abstrakt und beschreibe die Idee, aber nicht die Umsetzung. Und genau daraus entsteht ein Problem, was wir auf jeden Fall lösen müssen. Jeder baut seine eigene Struktur oder nennt die Ordner, so wie er das haben möchte.

**4:14** · Und das Teilen ist auch nicht so einfach. Deswegen kann mit diesem Vorgehen ganz schnell Chaos herrschen.

**4:21** · Kurz nachdem Karpathy sein Konzept vorgestellt hat, hat Google nachgelegt.

**4:25** · Und zwar mit dem Open Knowledge Format OKF. Google sagt selbst, sie machen aus Karpathys Muster einen offenen Standard, damit die Wikis austauschbar und auch skalierfähig sind. Das heißt, mit dem OKF haben wir immer dieselbe Struktur, wenn Dokumente oder Inhalte in dem Wiki abgelegt werden. Es ist egal, ob du oder ein Teammitglied Informationen in dem Wiki reinschreiben möchte. Mit dem OKF Format und der Cloud MD Datei werden ob das Cloud Code, Codex oder ein Hermes Agent ist, immer gleich arbeiten.

**4:53** · Die Spezifikation zu Googles OKF liegt ebenfalls auf GitHub. Auch hierfür wirst du den Link in der Videobeschreibung finden.

### Setup live: Vault, Terminal-Plugin, Claude Code

**5:03** · Jetzt werden wir beide Vorgehensweisen mit Obsidian verknüpfen. Ich habe zu Obsidian bereits mal ein Video gemacht.

**5:09** · Wenn du nicht genau weißt, was Obsidian ist und wie Obsidian funktioniert oder du wissen möchtest, wie du Obsidian Schritt für Schritt installierst, dann klick hier auf den Link hier oben irgendwo. Schau es dir an und dann kannst du hier wieder zurückkommen. Du installierst Obsidian und startest die App auf deinem Computer. Sobald du Obsidian startest, kannst du einen Vault anlegen. Und ein Vault ist eigentlich nur ein Ordner auf deinem Computer. Mehr nicht. Du klickst auf Erstellen und dann können wir jetzt einen Namen vergeben.

**5:33** · Und dieser Name, wie gesagt, ist einfach nur ein Ordnername. Name des Vaults ist in meinem Fall Angebote. Speicherort wählen wir aus und erstellen jetzt diesen Ordner. Dieser Ordner ist auf meinem Computer gespeichert. Wenn ich reinklicke, sehe ich hier eine Willkommensdatei. Dieselbe Willkommensdatei sehen wir nämlich auch hier. Das heißt, wenn ich jetzt Dokumente in Angebot hinzufüge, wie z.B.

**5:54** · dieses Bild, dann sehen wir hier in Obsidian oben links, dass ein Foto hinzugefügt wurde, ja? Aber das sind jetzt zwei Dokumente, die ich so nicht brauche, deswegen lösche ich sie.

**6:04** · Einmal die Datei löschen und einmal auch die Willkommensdatei löschen. Du siehst, mein Ordner ist jetzt auch leer. Als Nächstes klickst du auf Einstellungen, klickst auf externe Erweiterung. Du kannst dann auf eingeschränkten Modus verlassen und dann Community-Erweiterung durchsuchen. Wir haben die Übersicht aller Plugins, das sind über 6000 Plugins, die du hier findest. Und wir suchen erstmal nach Terminal. Bei Terminal klickst du auf aktivieren, dann auf installieren und dann können wir innerhalb von Obsidian auch unser Terminal zugreifen.

**6:31** · Links finden wir jetzt das Terminal-Zeichen, klicken einmal darauf, dann wählen wir den dritten Punkt Integrated aus und können jetzt auf unser Terminal zugreifen und auch Cloud aktivieren. Wir befinden uns bereits in dem richtigen Ordner Angebote und können jetzt einfach mit Cloud auf Cloud zugreifen. Kapartis gist lade ich mir hier oben rechts mit Download zip, ziehe mir die Datei in das Angebot-Ordner und entpacke es. In Obsidian sage ich, bitte lies LLM-Wiki aus dem aktuellen Ordner und lege das Gerüst nach Kapartis-Konzept an. Die Struktur wurde angelegt.

**7:01** · Links sehen wir, wir haben einmal einen raw-Ordner, dann Wiki, bestehend aus Index, einer log-Datei und wir haben unsere Cloud-MD-Datei.

**7:12** · Die Datei, die wir gerade eben heruntergeladen und entpackt haben, können wir hiermit löschen. Somit ist unsere Struktur in Obsidian sauber.

**7:18** · Genau dasselbe mache ich auch mit dem UKF-Schema, nur diesmal kopiere ich mir diesen Link, füge es in das Terminal ein, ist hier als Quelle hinterlegt, sage, setze das UKF-Schema in meinem Vault auf. UKF ist als Format in raw abgelegt und die Cloud-MD-Datei wurde auch angepasst, sehen wir auch an dieser Zeile. Im Graph-View, das ist die Darstellung, die ich zu Beginn gezeigt habe, sehen wir dann auch die Verknüpfung der einzelnen Dateien miteinander. Aktuell sehen wir die Cloud MD Datei, die Index, die Log Datei und die OKF Spezifikation. Ich füge ich Information zu Raw hinzu.

### Wissen einlesen und die ehrlichen Nachteile

**7:49** · Information können Dokumente wie Transkripte, PDFs, Bilder sein oder was du auch immer als Information verarbeiten möchtest. In meinem Fall ist es einmal ein Service Ordner und ein Transkripte Ordner. Im Terminal bei Cloud Code schreibe ich, übernehme die Inhalte aus beiden Ordnern, Transkripte und Service in das Wiki. Genauso gehst du vor, wenn du neue Dokumente, neue Information in deiner Vault hast. Du gehst im nächsten Schritt hin, sagst Cloud Code, bitte übernehme die Information in das Wiki.

**8:20** · Cloud Code orientiert sich jetzt erstmal an Karpathys Vorgehen. Also, was soll überhaupt gemacht werden? Danach orientiert er sich an das OKF System.

**8:30** · OKF sagt, nach welchem Format etwas gemacht werden muss und Karpathys Vorgehen beschreibt, was gemacht werden muss, also Wiki Einträge erstellen. Wiki Einträge sind fertig. jetzt einen Ordner namens Clients, wir haben einen Ordner namens Services und das Services haben wir weitere Dokumente. In der Index Datei sehen wir jetzt die genaue Struktur. Wir haben den Ordner Services und Clients und welche Dokumente und Inhalte darin enthalten sind. In der Log Datei können wir nachvollziehen, was wann passiert ist. Heute am 3.8. wurden die ersten Dokumente in das Wiki eingetragen.

**9:00** · Im Graph View sehen wir jetzt die Verknüpfungen und ich lass das jetzt mal so ein bisschen animieren und dann sehen wir, welche Dokumente in Obsidian verfügbar sind und wie sie miteinander verknüpft sind. Dein Ziel ist jetzt, das Wiki mit mehr Wissen anzureichern, damit KI Agenten sehr einfach auf das Wissen zugreifen können.

**9:18** · Hat dieses Vorgehen Nachteile? Das, was ich dir gerade eben gezeigt habe, hat auch ein paar kleine Nachteile.

**9:24** · Halluzination verschwinden nicht ganz komplett. Sie verfestigen sich eher.

**9:28** · Kleine Fehler, die beim Schreiben in das Wiki eintreten, werden zu einem Systemproblem, weil sie bei jedem weiteren Durchlauf als bereits geprüfte Grundlage behandelt werden. Es ist wichtig, dass die Rohquellen liegen bleiben, weil so kannst du jederzeit zurückgehen und die originalen Dateien einsehen. Kapati selbst sagt, sein Ansatz funktioniert gut bei ja 100 Quellen oder ein paar hundert Seiten.

**9:48** · Desto mehr Inhalte dein Wiki hat, desto komplizierter wird es. Es hätte mehr Token verbraucht, um die Inhalte durchzulesen. Dein Index mit dem Inhaltsverzeichnis kann schon allein ein Kontextfenster füllen. Zudem kommt ein sehr hoher Tokenverbrauch, wenn ein Wissensdatenbank größer als dein Kontextfenster wird. Was auch passieren kann, ist das beim Schreiben in das Wiki bestimmte Informationen weggelassen werden, die eventuell wichtig sind, die du selbst als Mensch nicht weggelassen hättest. Wir müssen auch immer bedenken, alles, was das Modell liest, geht über die Server des Anbieters. Und jede Quelle, die du in deinem Raw-Ordner ablegst, wird übertragen.

**10:18** · Um diese Punkte ein bisschen entgegenzuwirken, die ich gerade genannt habe, empfehle ich dir getrennte Vaults, vielleicht pro Lebensbereich oder pro Projekt aufzusetzen. Also, du hast irgendwie eins für Business, eins für privat, eine für Finanzen, eins für Kunden z.B.

**10:33** · Ansonsten hast du eventuell vermischte Wenn dein Hobby z.B. mit deinen Kundenprojekten in derselben Liste stehen, muss bei jeder Frage durchaus beides durchgelesen werden. Der Grund ist dein Index, weil du möchtest nicht deine Hobby mit deinen Kundenprojekten in einem Index haben. Gleichzeitig möchtest du aber auch nicht für jeden Kunden einen eigenen Vault erstellen, weil damit verlierst du genau, worum es geht, nämlich dass sich die Dinge auch verbinden und verknüpfen können.

**10:59** · Also, Kapati liefert die Logik, was passiert, wenn eine neue Quelle reinkommt. Google liefert das Format, wie die Dateien aussehen müssen, damit auch ein anderer Agent damit klar kommt.

**11:10** · Alles andere kommt in die Cloud-MD-Datei, die übrigens auch von allen anderen Agenten gelesen werden kann. Ohne diese Konzepte sammelst du keinen Wissensschatz, sondern hast eigentlich nur ein Datenmüll. Gerade als Einzelprojekt würde ich das dir auf jeden Fall empfehlen. In meinen Augen lohnt es sich, wenn du Obsidian für dich und deine Projekte aufsetzen möchtest.

**11:28** · Möchtest du dieses Vorgehen für dein ein Unternehmen ausrollen, dann wirst du auf jeden Fall auch an die Grenzen kommen.

**11:34** · Wenn dir dieses Video gefallen hat, dann lass doch gerne einen Like da. Abonniere auch gerne diesen Kanal, das hilft mir besonders weitere Menschen zu erreichen und dann sehen wir uns in dem nächsten Video.