import json
#!/usr/bin/env python3
"""Chiarea — static site generator. One template, two languages, seven pages.
Edit the dictionaries below, then run:  python3 build.py
"""
import pathlib, html

ROOT = pathlib.Path(__file__).parent
WA = '393894959526'

MARK = ('<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M76 37.4A34 34 0 1 0 76 62.6" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round"/>'
        '<path d="M44 50H80" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round"/><circle cx="88" cy="50" r="5.5" fill="#2E8B7A"/></svg>')
def icon(d, size=24, sw=1.8):
    return f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
I = {
 'cal':   icon('<rect x="3" y="4" width="18" height="17" rx="3"/><path d="M8 2v4M16 2v4M3 10h18"/>'),
 'pulse': icon('<path d="M3 12h3l2-5 4 10 3-7 2 2h4"/>'),
 'lines': icon('<path d="M4 7h16M4 12h10M4 17h7"/>'),
 'user':  icon('<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>'),
 'doc':   icon('<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 13h6M9 17h6"/>'),
 'chat':  icon('<path d="M4 5h16v11H9l-5 4z"/>'),
 'phone': icon('<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>'),
 'clock': icon('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
 'shield':icon('<path d="M12 3l7 3v5c0 5-3.5 8-7 10-3.5-2-7-5-7-10V6z"/>'),
 'star':  icon('<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>'),
 'bell':  icon('<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4zM10 20a2 2 0 0 0 4 0"/>'),
 'palette':icon('<circle cx="12" cy="12" r="9"/><circle cx="8" cy="10" r="1.2" fill="currentColor"/><circle cx="12" cy="7" r="1.2" fill="currentColor"/><circle cx="16" cy="10" r="1.2" fill="currentColor"/><path d="M12 21c-2 0-2-3 0-3h3a3 3 0 0 0 0-6"/>'),
 'wa': '<svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c.6.3 1.1.4 1.5.5.6.2 1.2.2 1.6.1.5-.1 1.5-.6 1.7-1.2s.2-1.1.2-1.2c-.1-.1-.3-.2-.5-.3z"/></svg>',
}

# ---------------------------------------------------------------- site map
# key -> (IT path, EN path). Paths are folders; each gets an index.html.
PAGES = {
 'home':    ('',             'en/'),
 'nutri':   ('kayan-nutri/', 'en/kayan-nutri/'),
 'fitness': ('kayan-fitness/','en/kayan-fitness/'),
 'projects':('progetti/',    'en/projects/'),
 'custom':  ('su-misura/',   'en/custom-software/'),
 'about':   ('chi-siamo/',   'en/about/'),
 'contact': ('contatti/',    'en/contact/'),
 'privacy': ('privacy/',     'en/privacy/'),
}
NAV = ['nutri','fitness','projects','about','contact']

# ---------------------------------------------------------------- shared copy
S = {
 'it': dict(cta='Parliamone', nv=dict(services='Servizi', menu='Menu', close='Chiudi', open_p='Apri i progetti', mega_h='Non lo promettiamo.<br>Lo abbiamo già costruito.', all='Tutti i progetti', live='Prova un progetto dal vivo', prods=(('nutri','Salute · Studi e cliniche','KAYAN Nutri','Gestionale multi-sede e app per il paziente.'),('fitness','Fitness · Palestre e club','KAYAN Fitness','App per i soci e dashboard per lo staff.'))), nav={'nutri':'KAYAN Nutri','fitness':'KAYAN Fitness','projects':'Progetti','custom':'Su misura','about':'Chi siamo','contact':'Contatti','privacy':'Privacy e cookie'},
            foot_copy='© 2027 Chiarea · chiarea.com', foot_note='Software su misura per aziende di ogni settore.', foot_places=('Italia','Emirati'), foot_cols=('Prodotti','Chiarea','Contatti'), foot_city='Roma',
            band_eye='Il primo passo', band_trust=('Risposta entro un giorno','Italiano, inglese, arabo','Nessun impegno'),
            band_h='Parliamone. <span class="acc">Trenta minuti bastano.</span>', band_p='Una chiamata senza impegno per capire se possiamo aiutarti.', band_b='Prenota una chiamata',
            wa_label='Scrivici su WhatsApp', other='EN', this='IT', lang='it', dir='', olang='en'),
 'en': dict(cta='Let’s talk', nv=dict(services='Services', menu='Menu', close='Close', open_p='Open projects', mega_h='We don’t promise it.<br>We’ve already built it.', all='All projects', live='Try a project live', prods=(('nutri','Health · Studios and clinics','KAYAN Nutri','Multi-site management and a patient app.'),('fitness','Fitness · Gyms and clubs','KAYAN Fitness','A member app and a staff dashboard.'))), nav={'nutri':'KAYAN Nutri','fitness':'KAYAN Fitness','projects':'Projects','custom':'Custom software','about':'About','contact':'Contact','privacy':'Privacy & cookies'},
            foot_copy='© 2027 Chiarea · chiarea.com', foot_note='Custom software for companies in every sector.', foot_places=('Italy','UAE'), foot_cols=('Products','Chiarea','Contact'), foot_city='Rome, Italy',
            band_eye='The first step', band_trust=('Reply within a day','Italian, English, Arabic','No obligation'),
            band_h='Let’s talk. <span class="acc">Thirty minutes is enough.</span>', band_p='A no-obligation call to see whether we can help.', band_b='Book a call',
            wa_label='Write to us on WhatsApp', other='IT', this='EN', lang='en', dir='en/', olang='it'),
}

# ---------------------------------------------------------------- page copy
C = {'it': {}, 'en': {}}

C['it']['home'] = dict(
 title='Chiarea — Software su misura per le aziende', desc='Chiarea progetta e sviluppa software su misura per aziende di ogni settore: gestionali, app mobili, piattaforme web, portali clienti e automazioni.',
 eyebrow='Software house · Italia · Emirati', h1='Il software che serve alla tua azienda. <span>Lo costruiamo noi.</span>',
 lead='Gestionali, app mobili, piattaforme web, portali per i clienti, automazioni. Progettiamo e sviluppiamo software su misura per aziende di ogni settore: dall’idea al lancio, e dopo.',
 b1='Parliamo del tuo progetto', b2='Guarda cosa abbiamo costruito',
 art_alt=('Dashboard gestionale realizzata da Chiarea','Agenda multi-sede realizzata da Chiarea','App mobile realizzata da Chiarea'),
 stats=[('2','piattaforme nostre, costruite da zero'),('3','lingue: italiano, inglese, arabo'),('7/7','assistenza, anche la sera'),('UE','dati su server europei')],
 what_eye='Cosa costruiamo', what_h='Se la tua azienda ne ha bisogno, si può costruire.', what_p='Non vendiamo un pacchetto: partiamo da come lavori e sviluppiamo quello che serve. Solo quello.',
 what=[('list','Gestionali e CRM','Clienti, agenda, documenti, fatture: il lavoro di ogni giorno in un solo strumento, fatto sul tuo modo di lavorare.'),
       ('phone','App mobili','Per i tuoi clienti o per il tuo team, con il tuo logo, pubblicate sugli store a tuo nome.'),
       ('user','Piattaforme web e portali','Aree riservate dove clienti e partner trovano pratiche, documenti e scadenze senza chiamarti.'),
       ('calendar','Prenotazioni e agende','Appuntamenti, corsi, sale e risorse: prenotati online, confermati da soli.'),
       ('swap','Automazioni e integrazioni','WhatsApp, notifiche, fatturazione, promemoria: il software fa da solo quello che oggi fai a mano.'),
       ('doc','Siti web','Chiari, veloci, in più lingue. Come questo.')],
 proof_eye='Già fatto', proof_h='Non lo promettiamo. Lo abbiamo già costruito.', proof_p='Due piattaforme nostre, progettate e sviluppate da zero: gestionale, app e tutto quello che c’è in mezzo. È la stessa squadra che costruirà il tuo software.',
 proofs=[('nutri','/assets/nutri/dash-agenda.webp','KAYAN Nutri','Gestionale multi-sede, app per il paziente, fatture e WhatsApp per studi di nutrizione e cliniche.','Scopri KAYAN Nutri'),
         ('fitness','/assets/fit/dash-home.webp','KAYAN Fitness','App con il marchio del club e dashboard per lo staff: schede, corsi, abbonamenti e incassi.','Scopri KAYAN Fitness')],
 proof_b='Prova un progetto dal vivo',
 met_eye='Come lavoriamo', met_h='Quattro passi, nessuna sorpresa.',
 steps=[('Una chiamata','Trenta minuti. Ci racconti come lavori oggi, dove perdi tempo, cosa vorresti non fare più a mano.'),
        ('Una demo con i tuoi dati','Prima di scrivere il prodotto, ti mostriamo una versione con i tuoi dati veri. Decidi guardando, non immaginando.'),
        ('Il prodotto, a tappe','Consegniamo una parte alla volta, usabile da subito. Ogni tappa ha un prezzo e una data, per iscritto.'),
        ('Restiamo','Assistenza, aggiornamenti, modifiche quando cambia il tuo lavoro. Un canone chiaro, senza costi nascosti.')],
 why_eye='Perché Chiarea', why_h='Chiarezza è una scelta di progetto.', why_lead='Il nome viene da «chiaro». Ogni schermata, ogni email, ogni fattura che facciamo deve capirsi senza spiegazioni.',
 why=[('Interfacce pulite','Poche cose per schermata, quelle giuste. Niente menu infiniti.'),('Il tuo marchio, non il nostro','App e portali con il tuo logo e il tuo dominio. Il tuo cliente vede te.'),
      ('Tecnologie solide','Flutter, Node.js, PostgreSQL: diffuse e documentate. Il software resta tuo.'),('Dati in Europa','Server in UE, backup quotidiani, conformità GDPR.')],
)
C['en']['home'] = dict(
 title='Chiarea — Custom software for businesses', desc='Chiarea designs and builds custom software for companies in every sector: management systems, mobile apps, web platforms, client portals and automation.',
 eyebrow='Software house · Italy · UAE', h1='The software your company needs. <span>We build it.</span>',
 lead='Management systems, mobile apps, web platforms, client portals, automation. We design and build custom software for companies in every sector: from the idea to launch, and beyond.',
 b1='Let’s talk about your project', b2='See what we’ve built',
 art_alt=('Management dashboard built by Chiarea','Multi-site agenda built by Chiarea','Mobile app built by Chiarea'),
 stats=[('2','platforms of our own, built from scratch'),('3','languages: Italian, English, Arabic'),('7/7','support, evenings included'),('EU','data on European servers')],
 what_eye='What we build', what_h='If your company needs it, it can be built.', what_p='We don’t sell a package: we start from how you work and build what you need. Only that.',
 what=[('list','Management systems and CRM','Clients, agenda, documents, invoices: everyday work in one tool, shaped around the way you work.'),
       ('phone','Mobile apps','For your clients or your team, with your logo, published on the stores in your name.'),
       ('user','Web platforms and portals','Private areas where clients and partners find files, documents and deadlines without calling you.'),
       ('calendar','Bookings and scheduling','Appointments, classes, rooms and resources: booked online, confirmed automatically.'),
       ('swap','Automation and integrations','WhatsApp, notifications, invoicing, reminders: the software does what you do by hand today.'),
       ('doc','Websites','Clear, fast, multilingual. Like this one.')],
 proof_eye='Already done', proof_h='We don’t promise it. We’ve already built it.', proof_p='Two platforms of our own, designed and developed from scratch: management system, app and everything in between. The same team will build your software.',
 proofs=[('nutri','/assets/nutri/dash-agenda.webp','KAYAN Nutri','Multi-site management, a patient app, invoicing and WhatsApp for nutrition studios and clinics.','Discover KAYAN Nutri'),
         ('fitness','/assets/fit/dash-home.webp','KAYAN Fitness','An app under the club’s brand and a staff dashboard: programs, classes, memberships and revenue.','Discover KAYAN Fitness')],
 proof_b='Try a project live',
 met_eye='How we work', met_h='Four steps, no surprises.',
 steps=[('One call','Thirty minutes. You tell us how you work today, where you lose time, what you’d rather stop doing by hand.'),
        ('A demo with your data','Before writing the product, we show you a version with your real data. You decide by looking, not imagining.'),
        ('The product, in stages','We deliver one part at a time, usable immediately. Every stage has a price and a date, in writing.'),
        ('We stay','Support, updates, changes when your work changes. One clear fee, no hidden costs.')],
 why_eye='Why Chiarea', why_h='Clarity is a design decision.', why_lead='The name comes from the Italian «chiaro», clear. Every screen, every email, every invoice we make has to be understood without explanation.',
 why=[('Clean interfaces','Few things per screen, the right ones. No endless menus.'),('Your brand, not ours','Apps and portals with your logo and your domain. Your client sees you.'),
      ('Solid technology','Flutter, Node.js, PostgreSQL: widespread and documented. The software stays yours.'),('Data in Europe','EU servers, daily backups, GDPR compliance.')],
)
C['it']['home'].update(
 h1='Il software che serve<br class="hm-br"> alla tua azienda. <span>Lo costruiamo noi.</span>',
 lead='Gestionali, app mobili, piattaforme web e automazioni: li disegniamo e li sviluppiamo su misura, per aziende di ogni settore. Dall’idea al lancio, e dopo.',
 art_alt=('Dashboard gestionale realizzata da Chiarea','Fatturazione realizzata da Chiarea','Agenda multi-sede realizzata da Chiarea','App mobile realizzata da Chiarea','App del cliente realizzata da Chiarea'),
 chips=[('Appuntamento confermato','dall’app · nessuna telefonata'),('Fattura inviata','in un clic'),('Nuova richiesta dal cliente','accetta · proponi · rifiuta')],
 what_eye='Cosa facciamo', what_h='Dal primo schizzo<br class="hm-br"> al software in produzione.', what_p='Design e sviluppo nello stesso team. Non vendiamo un pacchetto: partiamo da come lavori e costruiamo quello che serve.',
 sv_l=dict(ok='Confermato', wait='In attesa', inv='Fatturato', a1='Prenotazione', a2='Promemoria', a3='Fattura'),
 what=[('Gestionali e CRM','Gestionali e CRM','Clienti, agenda, documenti, fatture: il lavoro di ogni giorno in un solo strumento, fatto sul tuo modo di lavorare.'),
       ('UI/UX design','UI/UX design','Prima si disegna, poi si sviluppa. Ricerca, flussi, prototipi cliccabili e un’interfaccia che si capisce al primo sguardo.'),
       ('App mobili','App mobili','Per i tuoi clienti o per il tuo team, con il tuo logo, pubblicate sugli store a tuo nome.'),
       ('Piattaforme e portali','Piattaforme web e portali','Aree riservate dove clienti e partner trovano pratiche, documenti e scadenze.'),
       ('Prenotazioni','Prenotazioni e agende','Appuntamenti, corsi, sale e risorse: prenotati online, confermati da soli.'),
       ('Automazioni e integrazioni','Automazioni e integrazioni','WhatsApp, notifiche, fatturazione, promemoria: il software fa da solo quello che oggi fai a mano.'),
       ('Siti web','Siti web','Chiari, veloci, in più lingue. Come questo.')],
 proof_h='Non lo promettiamo. <span>Lo abbiamo già costruito.</span>', proof_p='Due piattaforme nostre, progettate e sviluppate da zero. È la stessa squadra che costruirà il tuo software.',
 case_l='Caso', case_alt=('KAYAN Nutri: agenda e conferme','KAYAN Nutri: app del paziente','KAYAN Fitness: dashboard','KAYAN Fitness: app del socio'),
 proofs=[('nutri','Salute · Studi e cliniche','KAYAN Nutri','Un gestionale multi-sede per lo studio e un’app con il suo marchio per il paziente, collegati tra loro.',['Gestionale web','App mobile','Fatturazione','WhatsApp','Portale clinica'],'Scopri KAYAN Nutri'),
         ('fitness','Fitness · Palestre e club','KAYAN Fitness','Un’app con il marchio del club per i soci e una dashboard per lo staff: un solo sistema, sempre allineato.',['Dashboard web','App mobile','Abbonamenti','Corsi e prenotazioni','Finanze'],'Scopri KAYAN Fitness')],
 next_h='Il prossimo potrebbe essere il tuo.', next_p='Prima di decidere, prova dal vivo un gestionale collegato alla sua app, con il nome della tua azienda.', next_b2='Parliamone',
)
C['it']['home'].update(
 met_h='Quattro passi,<br class="hm-br"> nessuna sorpresa.', met_p='Sai sempre a che punto siamo: ogni tappa ha un prezzo e una data, per iscritto. Decidi guardando, non immaginando.',
 st_l=dict(data='I tuoi dati', stage='Tappa', s1='consegnata', s2='in corso', s3='a data fissa', c1='Assistenza', c2='Aggiornamenti'),
 steps=[('La chiamata','Una chiamata','Trenta minuti. Ci racconti come lavori oggi, dove perdi tempo, cosa vorresti non fare più a mano.'),
        ('La demo','Una demo con i tuoi dati','Prima di scrivere il prodotto, ti mostriamo una versione con i tuoi dati veri.'),
        ('Lo sviluppo','Il prodotto, a tappe','Consegniamo una parte alla volta, usabile da subito. Ogni tappa ha un prezzo e una data.'),
        ('Il dopo','Restiamo','Assistenza, aggiornamenti, modifiche quando cambia il tuo lavoro. Un canone chiaro, senza costi nascosti.')],
 why_h='Chiarezza è<br class="hm-br"> una scelta <span>di progetto.</span>',
)
C['en']['home'].update(
 met_h='Four steps,<br class="hm-br"> no surprises.', met_p='You always know where we are: every stage has a price and a date, in writing. You decide by looking, not imagining.',
 st_l=dict(data='Your data', stage='Stage', s1='delivered', s2='in progress', s3='fixed date', c1='Support', c2='Updates'),
 steps=[('The call','One call','Thirty minutes. You tell us how you work today, where you lose time, what you’d rather stop doing by hand.'),
        ('The demo','A demo with your data','Before writing the product, we show you a version with your real data.'),
        ('The build','The product, in stages','We deliver one part at a time, usable immediately. Every stage has a price and a date.'),
        ('Afterwards','We stay','Support, updates, changes when your work changes. One clear fee, no hidden costs.')],
 why_h='Clarity is<br class="hm-br"> a design <span>decision.</span>',
)
C['en']['home'].update(
 h1='The software<br class="hm-br"> your company needs. <span>We build it.</span>',
 lead='Management systems, mobile apps, web platforms and automation: we design and build them to measure, for companies in every sector. From the idea to launch, and beyond.',
 art_alt=('Management dashboard built by Chiarea','Invoicing built by Chiarea','Multi-site agenda built by Chiarea','Mobile app built by Chiarea','Client app built by Chiarea'),
 chips=[('Appointment confirmed','from the app · no phone call'),('Invoice sent','in one click'),('New client request','accept · propose · decline')],
 what_eye='What we do', what_h='From the first sketch<br class="hm-br"> to software in production.', what_p='Design and development in the same team. We don’t sell a package: we start from how you work and build what you need.',
 sv_l=dict(ok='Confirmed', wait='Pending', inv='Invoiced', a1='Booking', a2='Reminder', a3='Invoice'),
 what=[('Management systems and CRM','Management systems and CRM','Clients, agenda, documents, invoices: everyday work in one tool, shaped around the way you work.'),
       ('UI/UX design','UI/UX design','Design first, then development. Research, flows, clickable prototypes and an interface people understand at first glance.'),
       ('Mobile apps','Mobile apps','For your clients or your team, with your logo, published on the stores in your name.'),
       ('Platforms and portals','Web platforms and portals','Private areas where clients and partners find files, documents and deadlines.'),
       ('Bookings','Bookings and scheduling','Appointments, classes, rooms and resources: booked online, confirmed automatically.'),
       ('Automation and integrations','Automation and integrations','WhatsApp, notifications, invoicing, reminders: the software does what you do by hand today.'),
       ('Websites','Websites','Clear, fast, multilingual. Like this one.')],
 proof_h='We don’t promise it. <span>We’ve already built it.</span>', proof_p='Two platforms of our own, designed and developed from scratch. The same team will build your software.',
 case_l='Case', case_alt=('KAYAN Nutri: agenda and confirmations','KAYAN Nutri: patient app','KAYAN Fitness: dashboard','KAYAN Fitness: member app'),
 proofs=[('nutri','Health · Studios and clinics','KAYAN Nutri','A multi-site management system for the studio and an app under its brand for the patient, connected to each other.',['Web management','Mobile app','Invoicing','WhatsApp','Clinic portal'],'Discover KAYAN Nutri'),
         ('fitness','Fitness · Gyms and clubs','KAYAN Fitness','An app under the club’s brand for members and a dashboard for staff: one system, always in sync.',['Web dashboard','Mobile app','Memberships','Classes and bookings','Finance'],'Discover KAYAN Fitness')],
 next_h='The next one could be yours.', next_p='Before you decide, try a live management system connected to its app, with your company’s name on it.', next_b2='Let’s talk',
)

TRY = {
 'it': dict(eye='Lo provi con il suo nome', pre='Ecco ', c='Colore', b='Provi tutto dal vivo', today='Oggi, giovedì 19 novembre',
   nutri=dict(default='il suo studio', post=' dentro KAYAN Nutri.', p='Scriva il nome dello studio: il gestionale prende il suo nome e il suo colore. Nella pagina Progetti prova dal vivo un gestionale collegato alla sua app.', f='Nome dello studio', ph='Studio Rossi', day='La giornata',
     rows=[('09:00','Alessia Mancini','Controllo · Studio 1','Confermata'),('10:00','Federica Lombardi','Prima visita · Studio 2','Confermata'),('11:00','Marco Bellini','Controllo · dall’app','Confermata')]),
   fitness=dict(default='il suo club', post=' dentro KAYAN Fitness.', p='Scriva il nome del club: la dashboard prende il suo nome e il suo colore. Nella pagina Progetti prova dal vivo un gestionale collegato alla sua app.', f='Nome del club', ph='Olimpia Club', day='Le lezioni di oggi',
     rows=[('07:30','Pilates','Sala 1 · 8 posti','Confermata'),('13:00','Functional','Sala 2 · 12 posti','Confermata'),('18:30','Yoga','Prenotata dall’app','Confermata')])),
 'en': dict(eye='Try it with your own name', pre='Here is ', c='Colour', b='Try everything live', today='Today, Thursday 19 November',
   nutri=dict(default='your studio', post=' inside KAYAN Nutri.', p='Type your studio’s name: the system takes your name and your colour. On the Projects page you try a live system connected to its app.', f='Studio name', ph='Rossi Studio', day='The day',
     rows=[('09:00','Alessia Mancini','Check-up · Room 1','Confirmed'),('10:00','Federica Lombardi','First visit · Room 2','Confirmed'),('11:00','Marco Bellini','Check-up · from the app','Confirmed')]),
   fitness=dict(default='your club', post=' inside KAYAN Fitness.', p='Type your club’s name: the dashboard takes your name and your colour. On the Projects page you try a live system connected to its app.', f='Club name', ph='Olimpia Club', day='Today’s classes',
     rows=[('07:30','Pilates','Room 1 · 8 spots','Confirmed'),('13:00','Functional','Room 2 · 12 spots','Confirmed'),('18:30','Yoga','Booked from the app','Confirmed')])),
}

C['it']['nutri'] = dict(
 title='KAYAN Nutri — Il gestionale per studi di nutrizione e cliniche, con l’app per il paziente | Chiarea',
 desc='Agenda multi-sede, scheda paziente, piani alimentari, fatture sanitarie e Sistema TS, WhatsApp dello studio, portale clinica e un’app per il paziente con il marchio dello studio.',
 eyebrow='KAYAN Nutri · per studi di nutrizione e cliniche',
 h1='Tra una visita<br>e l’altra,<br>lo studio c’è.',
 lead='Il gestionale per lo studio e un’app con il suo marchio per il paziente. Quello che lo studio scrive arriva nell’app; quello che il paziente fa arriva nella scheda.',
 b1='Segua il giro di una visita', b2='Lo provi qui',
 facts=[('Per lo studio','Gestionale dal browser'),('Per il paziente','App con il marchio dello studio'),('Per la clinica','Un portale dedicato')],
 badge_dash='Il gestionale dello studio', badge_link_h='Collegati', badge_link_p='«Sì, ci sarò» nell’app: spunta verde in agenda.',
 badge_video='L’app in 15 secondi', video_alt='L’app del paziente: Conferma, Oggi, Nutrizione, Acqua e peso, Visite',
 hero_dash_alt='Gestionale KAYAN Nutri: agenda dello studio con le conferme di domani', hero_req_alt='Gestionale KAYAN Nutri: richieste di visita dai pazienti',
 c_eye='01 · Il giro di una visita', c_h='Un dato solo, due schermi.',
 c_p='Segua Stefano, paziente dello studio, dal piano alla visita di controllo. Cinque passaggi: quello che fa uno, l’altro lo vede subito.',
 c_hint='Scorra: il giro avanza.', legend=('Lo studio','Il paziente'), actors={'studio':'Lo studio','paziente':'Il paziente'},
 g_studio='Lo studio vede', g_paz='Stefano vede', g_app='L’app del paziente', g_dash='Il gestionale dello studio', g_section='Sezione',
 g_of='di', g_restart='Ricomincia', g_prev='Passaggio precedente', to_app='studio → app', to_studio='app → studio',
 steps=[
  ('studio','Lunedì','Il piano','Il piano parte dallo studio.','La dottoressa prepara la settimana di Stefano: 7 giorni, 5 pasti, le calorie di ogni alimento. Poi glielo scrive.','Il piano settimanale, giorno per giorno, con le calorie di ogni pasto.','Il messaggio: «Ho caricato il nuovo piano da 1.800 kcal».','Piani alimentari','app-chat','dash-piano','app','L’app del paziente: chat con la nutrizionista','Il gestionale: piano alimentare settimanale'),
  ('paziente','Ogni giorno','I pasti','A casa lo segue, pasto per pasto.','Stefano spunta quello che mangia. A pranzo ha segnato 3 alimenti su 4, con il promemoria delle 13:00.','Il diario degli ultimi 7 giorni, nella scheda di Stefano.','I pasti del giorno, con grammi, calorie e promemoria.','Scheda paziente','app-pranzo','dash-paziente','studio','L’app del paziente: pranzo spuntato, 3 di 4','Il gestionale: la scheda di Stefano'),
  ('paziente','Giovedì','La richiesta','La visita si chiede dall’app.','Sceglie sede, specialista e orario: sabato 21 novembre alle 10:30. La richiesta arriva allo studio.','La richiesta: accetta, propone un altro orario o rifiuta, con un clic.','Gli orari liberi di ogni specialista, sede per sede.','Richieste dai pazienti','app-prenota','dash-richieste','studio','L’app del paziente: prenota una visita','Il gestionale: richieste dai pazienti'),
  ('paziente','La sera prima','La conferma','«Ci sarai?» arriva da sola.','La sera prima, ogni visita del giorno dopo riceve la richiesta di conferma. Nessuna telefonata.','In agenda, la spunta di chi ha confermato e a chi chiedere ancora.','«Sì, ci sarò» oppure «Non posso venire».','Agenda · Conferme','app-conferma','dash-conferme','studio','L’app del paziente: ci sarai domani alle 11:00?','Il gestionale: agenda con le conferme di domani'),
  ('studio','Alla visita','La visita','Alla visita, lo studio sa già tutto.','Aderenza, peso, acqua e visite chieste: la scheda si è aggiornata con quello che Stefano ha fatto nell’app.','Aderenza al 69%, −6,2 kg dall’inizio, l’acqua registrata dall’app.','Il suo peso dal primo giorno e quanto manca all’obiettivo.','Scheda · Panoramica','app-peso','dash-panoramica','studio','L’app del paziente: peso e misure','Il gestionale: panoramica della scheda di Stefano'),
 ],
 p_eye='02 · Provalo qui', p_h='Apra lo studio, senza installare nulla.',
 p_p='Scelga una sezione: la schermata cambia come nel gestionale e nell’app veri. Dati di prova, studio demo «Aurora».',
 p_app='L’app del paziente', p_dash='Il gestionale dello studio',
 app_tabs=[
  ('Oggi','app-oggi','La giornata del paziente','Il messaggio della nutrizionista e il prossimo pasto, già pesato.'),
  ('Nutrizione','app-pranzo','Il piano, pasto per pasto','Alimenti con grammi e calorie, il promemoria all’ora del pasto, «Segna tutto».'),
  ('Peso','app-peso','Peso e misure','Il grafico dal primo giorno, l’obiettivo e quanto manca.'),
  ('Visite','app-visite','Le visite','La prossima visita, quelle in programma e «Prenota una nuova visita».'),
  ('Chat','app-chat','Chat con lo studio','I messaggi con chi lo segue, con la conferma di lettura.'),
  ('Prescrizioni','app-prescrizioni','Prescrizioni','Gli integratori di oggi con «Segna preso», e gli esami richiesti.'),
 ],
 dash_tabs=[
  ('Oggi','dash-oggi','La giornata e «Da gestire»','Le visite di oggi con i tempi liberi, e le cose da fare: subito, oggi, quando puoi.'),
  ('Agenda','dash-agenda','Agenda dello studio','Una colonna per specialista, il filtro per sede, la nuova visita a lato.'),
  ('Scheda paziente','dash-paziente','Scheda paziente','Aderenza, peso, acqua, prossima visita e il diario degli ultimi 7 giorni.'),
  ('Fatture e TS','dash-fatture','Fatture sanitarie e Sistema TS','PDF esente IVA, bozze, pagamenti e le fatture da inviare al Sistema TS.'),
  ('WhatsApp','dash-whatsapp','Il WhatsApp dello studio','Il paziente riconosciuto dal numero, le note interne con @, gli esami salvati nei documenti.'),
  ('Clinica','dash-clinica','Portale clinica','Richieste, documenti condivisi e date proposte dalla clinica.'),
 ],
 m_eye='03 · Cosa c’è dentro', m_h='Lo studio, il paziente e la clinica.<br>In un posto solo.',
 m_p='Il gestionale per chi lavora nello studio, l’app per il paziente, il portale per la clinica: lo stesso paziente, gli stessi dati.',
 cols=[
  ('Il gestionale dello studio','dal browser','dark',[
   ('sun','Oggi e «Da gestire»','Le visite del giorno e le cose da fare, ognuna con il suo pulsante.'),
   ('calendar','Agenda multi-sede','Una colonna per specialista, una sede o tutte.'),
   ('user','Scheda paziente','Aderenza, peso, diario, documenti e fatture in un posto.'),
   ('leaf','Piani alimentari','Cicli di 7 giorni, pasti con grammi e calorie.'),
   ('receipt','Fatture e Sistema TS','Fatture sanitarie esenti IVA, pronte per il Sistema TS.'),
   ('chat','WhatsApp dello studio','Un numero per tutto lo studio, dentro il gestionale.'),
   ('pill','Prescrizioni','Integratori ed esami, in A4 con l’intestazione dello studio.'),
   ('list','Lista d’attesa','Si libera un posto? Il sistema propone a chi va bene.')]),
  ('L’app del paziente','con il marchio dello studio','tint',[
   ('sun','Oggi','Il messaggio della nutrizionista e il prossimo pasto.'),
   ('check','Piano e diario','Spunta i pasti; lo studio vede l’aderenza.'),
   ('drop','Acqua e peso','Un bicchiere alla volta, il peso dal primo giorno.'),
   ('calendar','Visite e conferme','Chiede una visita e risponde a «Ci sarai?».'),
   ('chat','Chat e notifiche','Lo studio a un messaggio di distanza.'),
   ('pill','Prescrizioni e documenti','«Segna preso» ogni giorno, esami e referti in un posto.')]),
  ('Il portale della clinica','per le cliniche partner','line',[
   ('swap','Richieste nei due sensi','Certificati, ricoveri e documenti, ognuno con il suo stato.'),
   ('doc','Documenti condivisi','Solo con il consenso del paziente, revocabile.'),
   ('phone','Segreteria','L’agenda della sua sede, in sola lettura, esportabile in PDF.'),
   ('bed','Hotellerie','Camere e sale prenotate dallo studio, confermate dalla clinica.')]),
 ],
 team_k='E dietro, il team', team_h='Assistenza 7 giorni su 7.', team_p='Quando serve, rispondiamo. Anche la sera, anche la domenica.',
 d_eye='Demo di 30 minuti · Assistenza 7 giorni su 7', d_h='Lo vediamo con l’agenda del suo studio?', d_p='Le sue sedi, i suoi specialisti, i suoi orari. Senza impegno.', d_b='Prenota la demo',
)

C['en']['nutri'] = dict(
 title='KAYAN Nutri — Practice management for nutrition studios and clinics, with a patient app | Chiarea',
 desc='Multi-site agenda, patient records, meal plans, healthcare invoicing and Sistema TS, the studio’s WhatsApp, a clinic portal and a patient app under the studio’s own brand.',
 eyebrow='KAYAN Nutri · for nutrition studios and clinics',
 h1='Between one visit<br>and the next,<br>the studio is there.',
 lead='Practice management for the studio and an app under its brand for the patient. What the studio writes reaches the app; what the patient does reaches the record.',
 b1='Follow one visit, start to finish', b2='Try it here',
 facts=[('For the studio','Management in the browser'),('For the patient','App under the studio’s brand'),('For the clinic','A dedicated portal')],
 badge_dash='The studio’s management system', badge_link_h='Connected', badge_link_p='“Yes, I’ll be there” in the app: a green tick in the agenda.',
 badge_video='The app in 15 seconds', video_alt='The patient app: Confirmation, Today, Nutrition, Water and weight, Visits',
 hero_dash_alt='KAYAN Nutri: the studio agenda with tomorrow’s confirmations', hero_req_alt='KAYAN Nutri: visit requests from patients',
 c_eye='01 · One visit, start to finish', c_h='One piece of data, two screens.',
 c_p='Follow Stefano, a patient of the studio, from the meal plan to his check-up. Five steps: what one side does, the other sees straight away.',
 c_hint='Scroll: the cycle moves on.', legend=('The studio','The patient'), actors={'studio':'The studio','paziente':'The patient'},
 g_studio='The studio sees', g_paz='Stefano sees', g_app='The patient app', g_dash='The studio’s system', g_section='Section',
 g_of='of', g_restart='Start again', g_prev='Previous step', to_app='studio → app', to_studio='app → studio',
 steps=[
  ('studio','Monday','The plan','The plan starts at the studio.','The doctor prepares Stefano’s week: 7 days, 5 meals, the calories of every food. Then she tells him.','The weekly plan, day by day, with the calories of each meal.','The message: “I’ve uploaded your new 1,800 kcal plan”.','Meal plans','app-chat','dash-piano','app','The patient app: chat with the nutritionist','The system: weekly meal plan'),
  ('paziente','Every day','The meals','At home he follows it, meal by meal.','Stefano ticks off what he eats. At lunch he has marked 3 foods out of 4, with the 1 pm reminder.','The last 7 days of the diary, in Stefano’s record.','The day’s meals, with grams, calories and reminders.','Patient record','app-pranzo','dash-paziente','studio','The patient app: lunch ticked off, 3 of 4','The system: Stefano’s record'),
  ('paziente','Thursday','The request','Visits are requested from the app.','He picks site, specialist and time: Saturday 21 November at 10:30. The request reaches the studio.','The request: accept, suggest another time or decline, in one click.','Each specialist’s free slots, site by site.','Patient requests','app-prenota','dash-richieste','studio','The patient app: book a visit','The system: patient requests'),
  ('paziente','The evening before','The confirmation','“Will you be there?” goes out by itself.','The evening before, every visit for the next day gets a confirmation request. No phone calls.','In the agenda, a tick for who has confirmed and who still needs asking.','“Yes, I’ll be there” or “I can’t come”.','Agenda · Confirmations','app-conferma','dash-conferme','studio','The patient app: will you be there tomorrow at 11:00?','The system: agenda with tomorrow’s confirmations'),
  ('studio','At the visit','The visit','At the visit, the studio already knows.','Adherence, weight, water and requested visits: the record has updated itself with what Stefano did in the app.','69% adherence, −6.2 kg since the start, water logged from the app.','His weight since day one and how far he is from the goal.','Record · Overview','app-peso','dash-panoramica','studio','The patient app: weight and measurements','The system: overview of Stefano’s record'),
 ],
 p_eye='02 · Try it here', p_h='Open the studio, nothing to install.',
 p_p='Pick a section: the screen changes as in the real system and app. Sample data, demo studio “Aurora”. Screens are in Italian.',
 p_app='The patient app', p_dash='The studio’s system',
 app_tabs=[
  ('Today','app-oggi','The patient’s day','The nutritionist’s message and the next meal, already weighed out.'),
  ('Nutrition','app-pranzo','The plan, meal by meal','Foods with grams and calories, a reminder at mealtime, “Mark all”.'),
  ('Weight','app-peso','Weight and measurements','The chart since day one, the goal and how far to go.'),
  ('Visits','app-visite','Visits','The next visit, the ones scheduled and “Book a new visit”.'),
  ('Chat','app-chat','Chat with the studio','Messages with whoever follows them, with read receipts.'),
  ('Prescriptions','app-prescrizioni','Prescriptions','Today’s supplements with “Mark as taken”, and the tests requested.'),
 ],
 dash_tabs=[
  ('Today','dash-oggi','The day and “To handle”','Today’s visits with the free time in between, and what to do: now, today, when you can.'),
  ('Agenda','dash-agenda','The studio’s agenda','One column per specialist, a filter by site, a new visit on the side.'),
  ('Patient record','dash-paziente','Patient record','Adherence, weight, water, next visit and the last 7 days of the diary.'),
  ('Invoices & TS','dash-fatture','Healthcare invoices and Sistema TS','VAT-exempt PDFs, drafts, payments and the invoices to send to Sistema TS.'),
  ('WhatsApp','dash-whatsapp','The studio’s WhatsApp','The patient recognised by number, internal notes with @, test results saved to documents.'),
  ('Clinic','dash-clinica','Clinic portal','Requests, shared documents and dates proposed by the clinic.'),
 ],
 m_eye='03 · What’s inside', m_h='The studio, the patient and the clinic.<br>In one place.',
 m_p='The management system for the studio team, the app for the patient, the portal for the clinic: the same patient, the same data.',
 cols=[
  ('The studio’s system','in the browser','dark',[
   ('sun','Today and “To handle”','The day’s visits and what to do, each with its own button.'),
   ('calendar','Multi-site agenda','One column per specialist, one site or all of them.'),
   ('user','Patient record','Adherence, weight, diary, documents and invoices in one place.'),
   ('leaf','Meal plans','7-day cycles, meals with grams and calories.'),
   ('receipt','Invoices and Sistema TS','VAT-exempt healthcare invoices, ready for Sistema TS.'),
   ('chat','The studio’s WhatsApp','One number for the whole studio, inside the system.'),
   ('pill','Prescriptions','Supplements and tests, on A4 with the studio’s letterhead.'),
   ('list','Waiting list','A slot frees up? The system suggests who it suits.')]),
  ('The patient app','under the studio’s brand','tint',[
   ('sun','Today','The nutritionist’s message and the next meal.'),
   ('check','Plan and diary','Tick off meals; the studio sees adherence.'),
   ('drop','Water and weight','One glass at a time, weight since day one.'),
   ('calendar','Visits and confirmations','Request a visit and answer “Will you be there?”.'),
   ('chat','Chat and notifications','The studio one message away.'),
   ('pill','Prescriptions and documents','“Mark as taken” every day, tests and reports in one place.')]),
  ('The clinic portal','for partner clinics','line',[
   ('swap','Requests both ways','Certificates, admissions and documents, each with its status.'),
   ('doc','Shared documents','Only with the patient’s consent, revocable.'),
   ('phone','Front desk','Its site’s agenda, read-only, exportable to PDF.'),
   ('bed','Hospitality','Rooms booked by the studio, confirmed by the clinic.')]),
 ],
 team_k='And behind it, the team', team_h='Support 7 days a week.', team_p='When it matters, we answer. Evenings and Sundays too.',
 d_eye='30-minute demo · Support 7 days a week', d_h='Shall we look at it with your studio’s agenda?', d_p='Your sites, your specialists, your hours. No commitment.', d_b='Book the demo',
)

C['it']['fitness'] = dict(
 title='KAYAN Fitness — L’app per palestre e club, con la dashboard per lo staff | Chiarea',
 desc='Un’app con il marchio del club per i soci e una dashboard web per lo staff: schede, esercizi in 3D, corsi e prenotazioni, nutrizione, sfide, abbonamenti e finanze.',
 eyebrow='KAYAN Fitness · per palestre e club',
 h1='Il suo club,<br>sul telefono<br>di ogni socio.',
 lead='Un’app con il marchio del club per i soci e una dashboard web per lo staff. Schede, corsi, nutrizione, sfide e incassi: un solo sistema, sempre allineato.',
 b1='Guardi una giornata al club', b2='Lo provi qui',
 facts=[('Per i soci','App per smartphone'),('Per lo staff','Dashboard dal browser'),('Il marchio','Nome e logo del club')],
 badge_dash='Dashboard dello staff', badge_link_h='Collegati', badge_link_p='Quello che il socio fa nell’app, lo staff lo ritrova nella dashboard.',
 badge_video='L’app in 15 secondi', video_alt='L’app KAYAN Fitness: Home, scheda, corsi, nutrizione e statistiche',
 hero_dash_alt='Dashboard KAYAN Fitness: la home dello staff',
 g_eye='01 · Una giornata al club', g_h='Dalle 7 alle 21, l’app e la dashboard lavorano insieme.',
 g_p='Segua Sofia, socia del club. Ogni cosa che fa sul telefono, lo staff la ritrova nella dashboard.',
 g_socio='Sofia vede', g_staff='Lo staff vede', g_app='L’app del socio', g_dash='La dashboard del club', g_section='Sezione',
 g_of='di', g_next='Ore', g_restart='Ricomincia', g_prev='Momento precedente', g_hint='Scorra: la giornata avanza.',
 steps=[
  ('07:00','Il piano','Il piano di oggi è già sul telefono','Sofia apre l’app: la scheda del giorno è pronta, esercizio per esercizio.','Gambe &amp; Glutei: 6 esercizi, 54 minuti.','Le schede del club, pronte da assegnare a ogni socio.','Schede','app-scheda','dash-schede','La scheda del giorno nell’app','Le schede di allenamento nella dashboard'),
  ('09:00','Il corso','Un posto prenotato in due tocchi','Sofia sceglie il corso e si prenota dall’app.','Le lezioni di oggi, con la sua già prenotata.','Le prenotazioni di ogni lezione, con i check-in.','Prenotazioni','app-corsi','dash-prenotazioni','I corsi del club nell’app','Le prenotazioni nella dashboard'),
  ('13:00','Il pranzo','Il pranzo nel diario, senza fatica','Sofia registra il pasto: calorie e macro si aggiornano da sole.','Le calorie rimaste e i pasti della giornata.','I piani alimentari, creati per ogni socio.','Nutrizione','app-nutrizione','dash-nutrizione','Il piano nutrizione nell’app','I piani alimentari nella dashboard'),
  ('18:00','La medaglia','Una medaglia nuova, un motivo per tornare','Allenamento finito: la sfida avanza e arriva una medaglia.','Le medaglie forgiate: 16 su 96.','Le sfide del club, create e seguite dalla dashboard.','Sfide','app-medaglie','dash-sfide','Le medaglie nell’app','Le sfide nella dashboard'),
  ('21:00','I conti','La giornata si chiude con i numeri chiari','Sofia guarda passi e calorie; il club, i suoi incassi.','Passi, calorie e chilometri della giornata.','Ricavi, spese e fatture insolute del club.','Finanze','app-statistiche','dash-finanze','Le statistiche nell’app','La panoramica finanziaria nella dashboard'),
 ],
 p_eye='02 · Provalo qui', p_h='Lo tocchi con mano, senza installare nulla.',
 p_p='Scelga una sezione: la schermata cambia come nell’app e nella dashboard vere. Dati di prova, club demo «Olimpia».',
 p_app='L’app del socio', p_dash='La dashboard del club',
 app_tabs=[
  ('Home','app-home','La giornata del socio','Piano di oggi, medaglie, sfide attive e progressi in una schermata.'),
  ('Allenamento','app-scheda','La scheda del giorno','Esercizi, minuti e calorie della seduta di oggi.'),
  ('Esercizi 3D','app-esercizi','Gli esercizi della scheda','Serie, ripetizioni e peso, con l’anteprima 3D di ogni movimento.'),
  ('Corsi','app-corsi','Corsi e lezioni','Le lezioni del giorno, per disciplina, da prenotare dall’app.'),
  ('Chat','app-chat','Chat con il coach','Domande e risposte dentro l’app.'),
  ('Statistiche','app-statistiche','Statistiche','Passi, calorie, chilometri e giorni attivi di fila.'),
 ],
 dash_tabs=[
  ('Home','dash-home','La home dello staff','Soci, fatturato, prenotazioni e lezioni appena si accede.'),
  ('Clienti','dash-clienti','Clienti','Ogni socio con il suo abbonamento e la scadenza.'),
  ('Abbonamenti','dash-abbonamenti','Abbonamenti','Iscritti attivi, in scadenza e scaduti, filtrati in un clic.'),
  ('Schede','dash-schede','Schede','Le schede di allenamento, pronte da assegnare.'),
  ('Promozioni','dash-promozioni','Promozioni','Codici e offerte a tempo, con i riscatti.'),
  ('Finanze','dash-finanze','Finanze','Ricavi, spese e fatture insolute del club.'),
 ],
 m_eye='03 · Cosa c’è dentro', m_h='Dodici moduli, un solo sistema.',
 m_p='Sei per i soci nell’app, sei per lo staff nella dashboard, tutti collegati tra loro.',
 m_app='Nell’app del socio', m_dash='Nella dashboard dello staff',
 mod_app=[('dumbbell','Schede di allenamento','La scheda del giorno, esercizio per esercizio.'),('cube','Esercizi in 3D','Ogni movimento mostrato su un modello 3D.'),('calendar','Corsi e lezioni','Le lezioni del club, da prenotare dall’app.'),('leaf','Nutrizione','Diario dei pasti con calorie e macro.'),('trophy','Sfide e medaglie','Traguardi, punti e record personali.'),('chat','Chat e community','Il coach e il club, dentro l’app.')],
 mod_dash=[('users','Clienti','La scheda di ogni socio e il suo storico.'),('card','Abbonamenti','Piani e abbonamenti attivi del club.'),('clock','Scadenze','Chi sta per scadere, prima che sia tardi.'),('clipboard','Schede e coach','Schede da assegnare, coach e sale.'),('megaphone','Promozioni e notifiche','Offerte e messaggi verso l’app dei soci.'),('chart','Finanze e fatture','Entrate, movimenti e fatture del club.')],
 d_eye='Demo di 30 minuti', d_h='Lo vediamo con i dati del suo club?', d_p='I suoi corsi, i suoi coach, i suoi soci. Senza impegno.', d_b='Prenota la demo',
)

C['en']['fitness'] = dict(
 title='KAYAN Fitness — The app for gyms and clubs, with a dashboard for staff | Chiarea',
 desc='An app under the club’s brand for members and a web dashboard for staff: programs, 3D exercises, classes and bookings, nutrition, challenges, memberships and finances.',
 eyebrow='KAYAN Fitness · for gyms and clubs',
 h1='Your club,<br>on every<br>member’s phone.',
 lead='An app under the club’s brand for members and a web dashboard for staff. Programs, classes, nutrition, challenges and revenue: one system, always in sync.',
 b1='See a day at the club', b2='Try it here',
 facts=[('For members','Smartphone app'),('For staff','Dashboard in the browser'),('The brand','The club’s name and logo')],
 badge_dash='Staff dashboard', badge_link_h='Connected', badge_link_p='What members do in the app, staff find in the dashboard.',
 badge_video='The app in 15 seconds', video_alt='The KAYAN Fitness app: home, program, classes, nutrition and statistics',
 hero_dash_alt='KAYAN Fitness dashboard: the staff home',
 g_eye='01 · A day at the club', g_h='From 7 am to 9 pm, the app and the dashboard work together.',
 g_p='Follow Sofia, a club member. Everything she does on her phone, staff find in the dashboard.',
 g_socio='Sofia sees', g_staff='Staff see', g_app='The member app', g_dash='The club dashboard', g_section='Section',
 g_of='of', g_next='', g_restart='Start again', g_prev='Previous moment', g_hint='Scroll: the day moves on.',
 steps=[
  ('7:00','The plan','Today’s plan is already on her phone','Sofia opens the app: today’s program is ready, exercise by exercise.','Legs &amp; Glutes: 6 exercises, 54 minutes.','The club’s programs, ready to assign to each member.','Programs','app-scheda','dash-schede','Today’s program in the app','Training programs in the dashboard'),
  ('9:00','The class','A spot booked in two taps','Sofia picks a class and books it from the app.','Today’s classes, with hers already booked.','Bookings for every class, with check-ins.','Bookings','app-corsi','dash-prenotazioni','The club’s classes in the app','Bookings in the dashboard'),
  ('13:00','Lunch','Lunch in the diary, effortlessly','Sofia logs her meal: calories and macros update by themselves.','Calories left and the day’s meals.','Meal plans, built for each member.','Nutrition','app-nutrizione','dash-nutrizione','The nutrition plan in the app','Meal plans in the dashboard'),
  ('18:00','The medal','A new medal, a reason to come back','Workout done: the challenge moves forward and a medal arrives.','Medals earned: 16 of 96.','The club’s challenges, created and tracked in the dashboard.','Challenges','app-medaglie','dash-sfide','Medals in the app','Challenges in the dashboard'),
  ('21:00','The numbers','The day closes with clear numbers','Sofia checks steps and calories; the club, its revenue.','The day’s steps, calories and kilometres.','The club’s revenue, expenses and unpaid invoices.','Finances','app-statistiche','dash-finanze','Statistics in the app','The financial overview in the dashboard'),
 ],
 p_eye='02 · Try it here', p_h='Get your hands on it, nothing to install.',
 p_p='Pick a section: the screen changes as in the real app and dashboard. Sample data, demo club “Olimpia”. Screens are in Italian.',
 p_app='The member app', p_dash='The club dashboard',
 app_tabs=[
  ('Home','app-home','The member’s day','Today’s plan, medals, active challenges and progress on one screen.'),
  ('Workout','app-scheda','Today’s program','Exercises, minutes and calories for today’s session.'),
  ('3D exercises','app-esercizi','The program’s exercises','Sets, reps and weight, with a 3D preview of each movement.'),
  ('Classes','app-corsi','Classes','Today’s classes by discipline, bookable from the app.'),
  ('Chat','app-chat','Chat with the coach','Questions and answers inside the app.'),
  ('Statistics','app-statistiche','Statistics','Steps, calories, kilometres and active-day streaks.'),
 ],
 dash_tabs=[
  ('Home','dash-home','The staff home','Members, revenue, bookings and classes as soon as you log in.'),
  ('Clients','dash-clienti','Clients','Every member with their membership and expiry.'),
  ('Memberships','dash-abbonamenti','Memberships','Active, expiring and expired members, filtered in one click.'),
  ('Programs','dash-schede','Programs','Training programs, ready to assign.'),
  ('Promotions','dash-promozioni','Promotions','Codes and time-limited offers, with redemptions.'),
  ('Finances','dash-finanze','Finances','The club’s revenue, expenses and unpaid invoices.'),
 ],
 m_eye='03 · What’s inside', m_h='Twelve modules, one system.',
 m_p='Six for members in the app, six for staff in the dashboard, all connected.',
 m_app='In the member app', m_dash='In the staff dashboard',
 mod_app=[('dumbbell','Training programs','Today’s program, exercise by exercise.'),('cube','3D exercises','Every movement shown on a 3D model.'),('calendar','Classes','The club’s classes, bookable from the app.'),('leaf','Nutrition','Meal diary with calories and macros.'),('trophy','Challenges and medals','Goals, points and personal records.'),('chat','Chat and community','The coach and the club, inside the app.')],
 mod_dash=[('users','Clients','Every member’s profile and history.'),('card','Memberships','The club’s plans and active memberships.'),('clock','Expiries','Who is about to expire, before it’s too late.'),('clipboard','Programs and coaches','Programs to assign, coaches and rooms.'),('megaphone','Promotions and notifications','Offers and messages to the members’ app.'),('chart','Finances and invoices','The club’s revenue, transactions and invoices.')],
 d_eye='30-minute demo', d_h='Shall we look at it with your club’s data?', d_p='Your classes, your coaches, your members. No commitment.', d_b='Book the demo',
)

C['it']['projects'] = dict(
 title='Progetti — Lo provi con il suo nome | Chiarea', desc='Scriva il nome della sua azienda: il gestionale e l’app prendono il suo nome e il suo colore, e li prova dal vivo. Poi i progetti già realizzati.',
 eyebrow='Progetti', h1='Cinque strumenti sparsi. Poi uno.',
 lead='Agenda su un telefono, clienti in Excel, documenti in PDF, WhatsApp personale, fatture altrove. Scorra: entrano tutti in un posto solo.',
 slots=[('AGENDA','Martedì 09:00 · Appuntamento','ag'),('CLIENTI','A12 · Rossi Srl · ultimo ordine','xl'),('DOCUMENTI','PDF · preventivo_marzo.pdf','pdf'),('WHATSAPP AZIENDALE','Buonasera, posso spostare l’appuntamento?','wa'),('FATTURE','33/2026 · 122,00 € · da incassare','fa')],
 frame_title='La sua azienda · Oggi', frame_sub='tutto in un posto',
 cfg_eye='Scriva la sua azienda', cfg_h_pre='Ecco ', cfg_h_post=', con il suo marchio.', cfg_default='la sua azienda',
 cfg_p='Tre campi. Il gestionale e l’app qui sotto prendono il suo nome e il suo colore. Poi li provi: sono collegati.',
 f_name='Nome dell’azienda', f_name_ph='Rossi & Partners', f_city='Città', f_city_ph='Roma', f_color='Colore',
 colors=[('#2E8B7A','Salvia'),('#3F5873','Blu'),('#7A4E9E','Prugna'),('#C2410C','Terracotta'),('#1A1F26','Inchiostro')],
 d_today='Oggi · gestionale', d_day='La giornata', d_new='+ Nuovo appuntamento', d_rows=[('09:00','Alessia Mancini','Appuntamento · Sala 1'),('10:00','Federica Lombardi','Consulenza · Sala 2')],
 d_conf='Confermato', d_wait='In attesa', d_newrow=('11:00','Marco Bellini','Appuntamento · domani'), d_hint_new='↑ Prema «Nuovo appuntamento»: il cliente riceve la richiesta sul telefono.',
 d_manage='Da gestire', d_wa_t='1 chat WhatsApp da leggere', d_wa_s='Marco B. · riconosciuto dal numero · «Posso portare i documenti?»', d_wa_a='Rispondi',
 d_ok_t='Appuntamento confermato dall’app', d_ok_s='Marco B. · domani 11:00 · nessuna telefonata', d_ts_t='3 fatture pronte da inviare', d_ts_s='già compilate · un clic',
 p_date='GIOVEDÌ 19 NOVEMBRE', p_hi='Buongiorno, <i>Marco</i>.', p_ask_eye='DOMANI · DA CONFERMARE', p_ask='Ci sarai domani alle 11:00?', p_ask_sub='Appuntamento', p_yes='✓ Sì, ci sarò', p_no='Non posso venire',
 p_next_eye='PROSSIMO APPUNTAMENTO', p_next='11:00 · Appuntamento', p_next_state='● Confermato', p_meal_eye='ULTIMO DOCUMENTO', p_meal='Preventivo n. 14', p_meal_sub='Inviato ieri · da firmare',
 p_wa_btn='Scrivi su WhatsApp', p_wa_msg='Posso portare i documenti domani?',
 hints=['Il gestionale e il telefono sono collegati: quello che fa da una parte, appare dall’altra.','Il cliente ha ricevuto la richiesta sul telefono. Tocchi «Sì, ci sarò».','Confermato senza telefonate. Ora provi a scrivere su WhatsApp dal telefono.','Appuntamento confermato e messaggio riconosciuto: nessuna telefonata, niente da ricopiare.'],
 cases_h='Chi l’ha già fatto.',
 cases=[('nutri','nutri-oggi.jpg','KAYAN Nutri','Tre sedi, un’agenda sola.','3 sedi · 4 specialisti · WhatsApp condiviso'),('fitness','fit-panoramica.jpg','KAYAN Fitness','Il club sul telefono di ogni socio.','575 esercizi 3D · 11 corsi · app a nome del club')],
 case_next=('Il tuo progetto','Il prossimo potrebbe essere il suo.','Portale clienti, app, gestionale: partiamo da come lavora.'),
 band_pre='Le va di vedere ', band_post=' con i dati veri?', band_p='Una demo con i suoi dati veri, il suo team, le sue sedi. Trenta minuti.', band_b='Prenota la demo',
)
C['en']['projects'] = dict(
 title='Projects — Try it with your own name | Chiarea', desc='Type your company’s name: the management software and the app take your name and colour, and you try them live. Then the projects already delivered.',
 eyebrow='Projects', h1='Five scattered tools. Then one.',
 lead='Agenda on a phone, clients in Excel, documents in PDF, personal WhatsApp, invoices elsewhere. Scroll: they all land in one place.',
 slots=[('AGENDA','Tuesday 09:00 · Appointment','ag'),('CLIENTS','A12 · Rossi Ltd · last order','xl'),('DOCUMENTS','PDF · quote_march.pdf','pdf'),('BUSINESS WHATSAPP','Good evening, can I move my appointment?','wa'),('INVOICES','33/2026 · €122.00 · to collect','fa')],
 frame_title='Your company · Today', frame_sub='all in one place',
 cfg_eye='Type your company', cfg_h_pre='Here is ', cfg_h_post=', under your brand.', cfg_default='your company',
 cfg_p='Three fields. The dashboard and the app below take your name and your colour. Then try them: they are connected.',
 f_name='Company name', f_name_ph='Rossi & Partners', f_city='City', f_city_ph='Rome', f_color='Colour',
 colors=[('#2E8B7A','Sage'),('#3F5873','Blue'),('#7A4E9E','Plum'),('#C2410C','Terracotta'),('#1A1F26','Ink')],
 d_today='Today · dashboard', d_day='The day', d_new='+ New appointment', d_rows=[('09:00','Alessia Mancini','Appointment · Room 1'),('10:00','Federica Lombardi','Consultation · Room 2')],
 d_conf='Confirmed', d_wait='Pending', d_newrow=('11:00','Marco Bellini','Appointment · tomorrow'), d_hint_new='↑ Press “New appointment”: the client gets the request on their phone.',
 d_manage='To handle', d_wa_t='1 WhatsApp chat to read', d_wa_s='Marco B. · recognised by number · “Can I bring the documents?”', d_wa_a='Reply',
 d_ok_t='Appointment confirmed from the app', d_ok_s='Marco B. · tomorrow 11:00 · no phone call', d_ts_t='3 invoices ready to send', d_ts_s='already filled in · one click',
 p_date='THURSDAY 19 NOVEMBER', p_hi='Good morning, <i>Marco</i>.', p_ask_eye='TOMORROW · TO CONFIRM', p_ask='Will you be there tomorrow at 11:00?', p_ask_sub='Appointment', p_yes='✓ Yes, I’ll be there', p_no='I can’t make it',
 p_next_eye='NEXT APPOINTMENT', p_next='11:00 · Appointment', p_next_state='● Confirmed', p_meal_eye='LATEST DOCUMENT', p_meal='Quote no. 14', p_meal_sub='Sent yesterday · to sign',
 p_wa_btn='Write on WhatsApp', p_wa_msg='Can I bring the documents tomorrow?',
 hints=['The dashboard and the phone are connected: what you do on one side appears on the other.','The client received the request on their phone. Tap “Yes, I’ll be there”.','Confirmed with no phone calls. Now try writing on WhatsApp from the phone.','Appointment confirmed and message recognised: no calls, nothing to copy over.'],
 cases_h='Who has already done it.',
 cases=[('nutri','nutri-oggi.jpg','KAYAN Nutri','Three sites, one agenda.','3 sites · 4 specialists · shared WhatsApp'),('fitness','fit-panoramica.jpg','KAYAN Fitness','The club on every member’s phone.','575 3D exercises · 11 classes · app in the club’s name')],
 case_next=('Your project','The next one could be yours.','Client portal, app, management tool: we start from how you work.'),
 band_pre='Would you like to see ', band_post=' with real data?', band_p='A demo with your real data, your team, your sites. Thirty minutes.', band_b='Book the demo',
)

C['it']['custom'] = dict(
 title='Software su misura — Chiarea', desc='Portali clienti, siti, app, gestionali che non esistono ancora. Partiamo da come lavori e costruiamo solo quello che serve.',
 eyebrow='Su misura', h1='Quello che fai ogni giorno, in un software fatto per te.',
 lead='Un portale clienti, un sito, un’app, un gestionale interno. Partiamo da come lavori e costruiamo solo quello che serve, nel tuo marchio.',
 b1='Raccontaci il progetto',
 what_h='Cosa costruiamo', what=[('Gestionali','Agende, anagrafiche, documenti, fatture: il lavoro di ogni giorno in uno strumento che segue il tuo modo di fare.'),('App per i tuoi clienti','iOS e Android, con il tuo logo, pubblicate sugli store a tuo nome.'),('Portali clienti','Un’area riservata dove il cliente vede pratiche, documenti e scadenze senza chiamarti.'),('Siti web','Chiari, veloci, in più lingue. Come questo.')],
 how_h='Come lavoriamo', how=[('01','Una chiamata','Trenta minuti. Ci racconti come lavori oggi, dove perdi tempo, cosa vorresti non fare più a mano. Nessun preventivo a scatola chiusa.'),('02','Una demo con i tuoi dati','Prima di scrivere il prodotto, ti mostriamo una versione con i tuoi dati veri. Decidi guardando, non immaginando.'),('03','Il prodotto, a tappe','Consegniamo una parte alla volta, usabile da subito. Ogni tappa ha un prezzo e una data.'),('04','Restiamo','Assistenza su WhatsApp, aggiornamenti, piccole modifiche quando cambia il tuo lavoro. Un canone chiaro.')],
 tech_h='Come è fatto, sotto', tech_p='Tecnologie solide e diffuse, niente di esotico: se un giorno vorrai cambiare fornitore, potrai.',
 tech=['Flutter per le app iOS e Android','Node.js e PostgreSQL per i server','Hosting in Unione Europea, backup quotidiani','GDPR, anche per dati sanitari','Italiano, inglese, arabo'],
 case_h='Progetti', case_p='[Qui andrà un progetto raccontato in tre righe: il cliente, il problema, cosa abbiamo costruito. Da scegliere insieme a te.]',
)
C['en']['custom'] = dict(
 title='Custom software — Chiarea', desc='Client portals, websites, apps, management tools that don’t exist yet. We start from how you work and build only what you need.',
 eyebrow='Custom software', h1='What you do every day, in software made for you.',
 lead='A client portal, a website, an app, an internal management tool. We start from how you work and build only what you need, under your brand.',
 b1='Tell us about your project',
 what_h='What we build', what=[('Management tools','Agendas, records, documents, invoices: everyday work in a tool that follows the way you do it.'),('Apps for your clients','iOS and Android, with your logo, published on the stores in your name.'),('Client portals','A reserved area where clients see files, documents and deadlines without calling you.'),('Websites','Clear, fast, multilingual. Like this one.')],
 how_h='How we work', how=[('01','One call','Thirty minutes. You tell us how you work today, where you lose time, what you’d rather stop doing by hand. No blind quotes.'),('02','A demo with your data','Before writing the product, we show you a version with your real data. You decide by looking, not imagining.'),('03','The product, in stages','We deliver one part at a time, usable immediately. Every stage has a price and a date.'),('04','We stay','Support on WhatsApp, updates, small changes when your work changes. One clear fee.')],
 tech_h='What’s underneath', tech_p='Solid, widespread technologies, nothing exotic: if one day you want to change supplier, you can.',
 tech=['Flutter for iOS and Android apps','Node.js and PostgreSQL on the server','Hosting in the European Union, daily backups','GDPR, health data included','Italian, English, Arabic'],
 case_h='Projects', case_p='[A project told in three lines will go here: the client, the problem, what we built. To be chosen together.]',
)

C['it']['about'] = dict(
 title='Chi siamo — Chiarea', desc='Chiarea: prodotti software e progetti su misura, pensati e costruiti in casa tra l’Italia e gli Emirati.',
 eyebrow='Chi siamo', h1='Una piccola società, che fa poche cose e le fa chiare.',
 lead='Chiarea nasce nel 2026 dall’esperienza di KAYAN: anni passati a costruire gestionali e app per palestre, studi di nutrizione e cliniche, ascoltando chi li usa ogni giorno.',
 name='Un team piccolo, che fa tutto in casa.', role='Chi c’è dietro',
 facts=[('In casa','Design, sviluppo e assistenza'),('Tre lingue','Italiano, inglese, arabo'),('Tra due paesi','Italia · Emirati')],
 bio='Ogni prodotto Chiarea nasce e cresce nello stesso team: parliamo con chi lo userà, disegniamo le schermate, scriviamo il codice e restiamo accanto allo studio o alla palestra dopo il lancio. Nessun passaggio di mano, nessun fornitore in mezzo.',
 team_h='Il team', team_p='Sviluppo, design e assistenza lavorano insieme tra l’Italia e gli Emirati; per l’Italia c’è un responsabile commerciale dedicato.',
 val_h='In cosa crediamo', vals=[('Chiaro batte completo','Meglio una funzione che si capisce di dieci che si cercano.'),('Il tuo marchio','Il software è tuo: il tuo logo, il tuo dominio, i tuoi clienti.'),('Vicini','Rispondiamo su WhatsApp, in italiano, inglese o arabo. Anche la sera.'),('Senza sorprese','Prezzi e date per iscritto, prima di cominciare.')],
)
C['en']['about'] = dict(
 title='About — Chiarea', desc='Chiarea: software products and custom projects, designed and built in-house between Italy and the UAE.',
 eyebrow='About', h1='A small company that does few things, and does them clearly.',
 lead='Chiarea was born in 2026 out of the KAYAN experience: years spent building management software and apps for gyms, nutrition studios and clinics, listening to the people who use them every day.',
 name='A small team that does everything in-house.', role='Who’s behind it',
 facts=[('In-house','Design, development and support'),('Three languages','Italian, English, Arabic'),('Two countries','Italy · UAE')],
 bio='Every Chiarea product is born and grows within the same team: we talk to the people who will use it, design the screens, write the code and stay with the studio or gym after launch. No hand-offs, no suppliers in between.',
 team_h='The team', team_p='Development, design and support work together between Italy and the UAE; Italy has a dedicated sales lead.',
 val_h='What we believe', vals=[('Clear beats complete','One feature you understand beats ten you have to look for.'),('Your brand','The software is yours: your logo, your domain, your clients.'),('Close by','We answer on WhatsApp, in Italian, English or Arabic. Evenings too.'),('No surprises','Prices and dates in writing, before we start.')],
)

C['it']['contact'] = dict(
 title='Contatti — Chiarea', desc='Scrivici su WhatsApp o lascia i tuoi dati: rispondiamo entro un giorno lavorativo.',
 eyebrow='Contatti', h1='Parliamone. Trenta minuti bastano.', lead='Scrivici su WhatsApp o lascia i tuoi dati: rispondiamo entro un giorno lavorativo.',
 wa='+39 389 495 9526 · WhatsApp', mail='info@chiarea.com', addr='Roma',
 f=[('nome','Nome','Nome e cognome'),('contatto','Email o telefono','Dove possiamo risponderti'),('attivita','Cosa fai','Studio medico, nutrizionista, palestra…')],
 f_msg=('messaggio','Messaggio','Raccontaci in due righe cosa ti serve'), f_btn='Invia la richiesta', f_note='Il messaggio si apre in WhatsApp, già scritto: devi solo premere invia.', f_intro='Ciao Chiarea, vi scrivo dal sito.',
 faq_h='Domande frequenti', faq=[('Quanto costa?','Dipende da cosa serve. Per KAYAN Nutri e KAYAN Fitness c’è un canone annuale per studio o palestra; per i progetti su misura un prezzo a tappe, per iscritto. Te lo diciamo alla prima chiamata.'),('In quanto tempo?','Un prodotto pronto si attiva in pochi giorni, con i tuoi dati. Un progetto su misura parte con una demo in 2–4 settimane.'),('I dati dove stanno?','Su server in Unione Europea, con backup quotidiani. Restano tuoi: puoi esportarli quando vuoi.'),('Fate assistenza?','Sì, su WhatsApp, in italiano, inglese o arabo. Anche sera e weekend quando serve.')],
)
C['en']['contact'] = dict(
 title='Contact — Chiarea', desc='Write to us on WhatsApp or leave your details: we reply within one working day.',
 eyebrow='Contact', h1='Let’s talk. Thirty minutes is enough.', lead='Write to us on WhatsApp or leave your details: we reply within one working day.',
 wa='+39 389 495 9526 · WhatsApp', mail='info@chiarea.com', addr='Rome, Italy',
 f=[('nome','Name','First and last name'),('contatto','Email or phone','Where we can reach you'),('attivita','What you do','Medical practice, nutritionist, gym…')],
 f_msg=('messaggio','Message','Tell us in two lines what you need'), f_btn='Send request', f_note='The message opens in WhatsApp, already written: you just press send.', f_intro='Hi Chiarea, I’m writing from the website.',
 faq_h='Frequently asked', faq=[('How much does it cost?','It depends on what you need. KAYAN Nutri and KAYAN Fitness have a yearly fee per studio or gym; custom projects are priced in stages, in writing. We tell you on the first call.'),('How long does it take?','A ready-made product goes live in a few days, with your data. A custom project starts with a demo in 2–4 weeks.'),('Where is the data?','On servers in the European Union, with daily backups. It stays yours: export it whenever you want.'),('Do you offer support?','Yes, on WhatsApp, in Italian, English or Arabic. Evenings and weekends too when needed.')],
)

C['it']['privacy'] = dict(
 title='Privacy e cookie — Chiarea', desc='Informativa sulla privacy e sui cookie del sito chiarea.com.',
 eyebrow='Privacy e cookie', h1='Privacy e cookie.', updated='Ultimo aggiornamento: dicembre 2026',
 sections=[
  ('Titolare del trattamento','Chiarea · Roma · email info@chiarea.com. Per qualsiasi richiesta sui tuoi dati scrivi a questo indirizzo.'),
  ('Quali dati raccogliamo','Questo sito non ha moduli che inviano dati ai nostri server: il modulo contatti apre WhatsApp sul tuo telefono con il messaggio già scritto, e quello che invii resta tra te e WhatsApp. Il server che ospita il sito registra, come ogni server, indirizzo IP, pagina richiesta, data e ora, per ragioni tecniche e di sicurezza, per un periodo limitato.'),
  ('Cookie','Il sito non usa cookie di profilazione né strumenti di analisi di terze parti. Per questo non c’è un banner: non c’è niente da accettare.'),
  ('I tuoi diritti','Puoi chiedere in ogni momento accesso, rettifica, cancellazione o limitazione dei dati che ti riguardano, e puoi rivolgerti al Garante per la protezione dei dati personali. Scrivi a info@chiarea.com.'),
  ('Dati nei nostri prodotti','I dati trattati dentro KAYAN Nutri, KAYAN Fitness e nei progetti su misura sono regolati dai contratti con i singoli clienti e dalle loro informative: lo studio o la palestra è il titolare, Chiarea il responsabile del trattamento.'),
 ],
)
C['en']['privacy'] = dict(
 title='Privacy & cookies — Chiarea', desc='Privacy and cookie notice for chiarea.com.',
 eyebrow='Privacy & cookies', h1='Privacy and cookies.', updated='Last updated: December 2026',
 sections=[
  ('Data controller','Chiarea · Rome, Italy · email info@chiarea.com. For any request about your data, write to this address.'),
  ('What we collect','This site has no forms that send data to our servers: the contact form opens WhatsApp on your phone with the message already written, and what you send stays between you and WhatsApp. The server hosting the site logs, like any server, IP address, requested page, date and time, for technical and security reasons, for a limited period.'),
  ('Cookies','The site uses no profiling cookies and no third-party analytics. That is why there is no banner: there is nothing to accept.'),
  ('Your rights','You can at any time request access, rectification, erasure or restriction of the data concerning you, and you can contact the Italian Data Protection Authority (Garante). Write to info@chiarea.com.'),
  ('Data in our products','Data processed inside KAYAN Nutri, KAYAN Fitness and custom projects is governed by the contracts with each client and their own notices: the studio or gym is the controller, Chiarea the processor.'),
 ],
)

S['it'].update(mod_n='moduli', demo_trust=('Demo di 30 minuti','Con i suoi dati','Senza impegno'))
S['en'].update(mod_n='modules', demo_trust=('30-minute demo','With your data','No obligation'))
C['it']['nutri']['x'] = dict(
 lead='Un gestionale per lo studio. Un’app con il suo marchio per il paziente. Quello che scrive uno, l’altro lo vede subito.',
 scene=('dash-richieste','dash-fatture','dash-conferme','app-conferma','app-oggi'),
 alts=('KAYAN Nutri: richieste di visita dai pazienti','KAYAN Nutri: fatture sanitarie','KAYAN Nutri: agenda dello studio con le conferme','App del paziente: «Ci sarai?»','App del paziente: la giornata'),
 chips=[('«Sì, ci sarò»','spunta verde in agenda'),('Fattura sanitaria','pronta per il Sistema TS'),('Nuova richiesta di visita','dall’app del paziente')],
 d_h='Lo vediamo con l’agenda <span class="acc">del suo studio?</span>')
C['en']['nutri']['x'] = dict(
 lead='A management system for the studio. An app under your brand for the patient. What one writes, the other sees right away.',
 scene=('dash-richieste','dash-fatture','dash-conferme','app-conferma','app-oggi'),
 alts=('KAYAN Nutri: visit requests from patients','KAYAN Nutri: healthcare invoices','KAYAN Nutri: the studio agenda with confirmations','Patient app: “Will you be there?”','Patient app: the day'),
 chips=[('“Yes, I’ll be there”','green tick in the agenda'),('Healthcare invoice','ready for Sistema TS'),('New visit request','from the patient app')],
 d_h='Shall we look at it with <span class="acc">your studio’s agenda?</span>')
C['it']['fitness']['x'] = dict(
 lead='Un’app con il marchio del club per i soci. Una dashboard per lo staff. Un solo sistema: quello che succede in sala, l’ufficio lo vede subito.',
 scene=('dash-clienti','dash-finanze','dash-home','app-home','app-scheda'),
 alts=('KAYAN Fitness: clienti','KAYAN Fitness: finanze','KAYAN Fitness: la home dello staff','App del socio: home','App del socio: la scheda del giorno'),
 chips=[('Corso prenotato','in due tocchi, dall’app'),('Abbonamento rinnovato','incasso registrato'),('Nuova medaglia','un motivo per tornare')],
 g_h='Una giornata al club,<br class="hm-br"> due schermi.', dir='app → staff', m_sub=('per smartphone','dal browser'),
 d_h='Lo vediamo con i dati <span class="acc">del suo club?</span>')
C['en']['fitness']['x'] = dict(
 lead='An app under the club’s brand for members. A dashboard for staff. One system: what happens on the floor, the office sees right away.',
 scene=('dash-clienti','dash-finanze','dash-home','app-home','app-scheda'),
 alts=('KAYAN Fitness: clients','KAYAN Fitness: finance','KAYAN Fitness: the staff home','Member app: home','Member app: today’s workout'),
 chips=[('Class booked','two taps, from the app'),('Membership renewed','payment recorded'),('New medal','a reason to come back')],
 g_h='One day at the club,<br class="hm-br"> two screens.', dir='app → staff', m_sub=('for smartphone','from the browser'),
 d_h='Shall we look at it with <span class="acc">your club’s data?</span>')
C['it']['projects']['x'] = dict(
 hero_eye='Progetti · due piattaforme nostre', hero_h1='Non lo promettiamo. <span>Lo abbiamo già costruito.</span>',
 hero_lead='Due piattaforme nate da zero, al lavoro ogni giorno. Le apra, le provi con il nome della sua azienda: poi ne parliamo.',
 b1='Lo provi con il suo nome', b2='Parliamo del suo progetto', idx3='Il suo progetto', case_l='Caso', open='Apra', **{'try':'Lo provi qui'},
 alts=('KAYAN Nutri: agenda e conferme','KAYAN Nutri: app del paziente','KAYAN Fitness: dashboard','KAYAN Fitness: app del socio'),
 cases=[('nutri','Salute · Studi e cliniche','KAYAN Nutri','Tre sedi, un’agenda sola.','Un gestionale multi-sede per lo studio e un’app con il suo marchio per il paziente, collegati tra loro.',[('3','sedi'),('4','specialisti'),('1','WhatsApp condiviso')],['Gestionale web','App mobile','Fatture e Sistema TS','Portale clinica']),
        ('fitness','Fitness · Palestre e club','KAYAN Fitness','Il club sul telefono di ogni socio.','Un’app con il marchio del club per i soci e una dashboard per lo staff: un solo sistema, sempre allineato.',[('575','esercizi 3D'),('11','corsi'),('12','moduli')],['Dashboard web','App mobile','Abbonamenti','Finanze'])],
 live_eye='Dal vivo', cfg_k='Tre campi',
 chaos_eye='Prima e dopo', chaos_h='Cinque strumenti sparsi.<br class="hm-br"> Poi uno.', chaos_p='Agenda su un telefono, clienti in Excel, documenti in PDF, WhatsApp personale, fatture altrove. Entrano tutti in un posto solo.')
C['en']['projects']['x'] = dict(
 hero_eye='Projects · two platforms of our own', hero_h1='We don’t promise it. <span>We’ve already built it.</span>',
 hero_lead='Two platforms built from scratch, at work every day. Open them, try them with your company’s name, then let’s talk.',
 b1='Try it with your name', b2='Let’s talk about your project', idx3='Your project', case_l='Case', open='Open', **{'try':'Try it here'},
 alts=('KAYAN Nutri: agenda and confirmations','KAYAN Nutri: patient app','KAYAN Fitness: dashboard','KAYAN Fitness: member app'),
 cases=[('nutri','Health · Studios and clinics','KAYAN Nutri','Three sites, one agenda.','A multi-site management system for the studio and an app under its brand for the patient, connected to each other.',[('3','sites'),('4','specialists'),('1','shared WhatsApp')],['Web management','Mobile app','Invoices and Sistema TS','Clinic portal']),
        ('fitness','Fitness · Gyms and clubs','KAYAN Fitness','The club on every member’s phone.','An app under the club’s brand for members and a dashboard for staff: one system, always in sync.',[('575','3D exercises'),('11','classes'),('12','modules')],['Web dashboard','Mobile app','Memberships','Finance'])],
 live_eye='Live', cfg_k='Three fields',
 chaos_eye='Before and after', chaos_h='Five scattered tools.<br class="hm-br"> Then one.', chaos_p='The agenda on a phone, clients in Excel, documents in PDF, a personal WhatsApp, invoices somewhere else. They all fit in one place.')

S['it']['bk'] = dict(cta='Prenota una chiamata', demo='Prenota la demo', title='Prenota una chiamata · 30 minuti', s1='Scegli il giorno', s2='Scegli l’ora', s3='I tuoi dati', tz='ora di Roma',
  noslot='Nessun orario va bene? Scrivici su WhatsApp e ne troviamo uno.', dur='30 minuti · videochiamata o telefono', name='Nome', name_ph='Nome e cognome', contact='Email o telefono', contact_ph='Dove ti confermiamo l’orario',
  about='Di cosa parliamo', about_ph='Due righe su cosa ti serve', submit='Prenota la chiamata', note='Si apre WhatsApp con la richiesta già scritta: basta premere invia. Ti confermiamo l’orario entro un giorno lavorativo.',
  mail='Preferisci inviarla per email', pick='Scegli un giorno e un’ora', cont='Continua con', more='Altri giorni nel calendario completo', close='Chiudi', prev='Mese precedente', next='Mese successivo', min='30 min',
  months=['Gennaio','Febbraio','Marzo','Aprile','Maggio','Giugno','Luglio','Agosto','Settembre','Ottobre','Novembre','Dicembre'], wd=['L','M','M','G','V','S','D'], wd3=['LUN','MAR','MER','GIO','VEN','SAB','DOM'],
  days=['Lunedì','Martedì','Mercoledì','Giovedì','Venerdì','Sabato','Domenica'], msg='Ciao Chiarea, vorrei prenotare una chiamata di 30 minuti.', when='Quando', subject='Richiesta di chiamata',
  nojs='Per prenotare scrivici su WhatsApp al +39 389 495 9526 o a info@chiarea.com.', wa='393894959526', email='info@chiarea.com', lower=True)
S['en']['bk'] = dict(cta='Book a call', demo='Book the demo', title='Book a call · 30 minutes', s1='Pick a day', s2='Pick a time', s3='Your details', tz='Rome time',
  noslot='No time works? Write to us on WhatsApp and we’ll find one.', dur='30 minutes · video call or phone', name='Name', name_ph='First and last name', contact='Email or phone', contact_ph='Where we confirm the time',
  about='What we’ll talk about', about_ph='Two lines on what you need', submit='Book the call', note='WhatsApp opens with the request already written: just press send. We confirm the time within one working day.',
  mail='Prefer to send it by email', pick='Pick a day and a time', cont='Continue with', more='More days in the full calendar', close='Close', prev='Previous month', next='Next month', min='30 min',
  months=['January','February','March','April','May','June','July','August','September','October','November','December'], wd=['M','T','W','T','F','S','S'], wd3=['MON','TUE','WED','THU','FRI','SAT','SUN'],
  days=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'], msg='Hi Chiarea, I’d like to book a 30-minute call.', when='When', subject='Call request',
  nojs='To book, write to us on WhatsApp at +39 389 495 9526 or at info@chiarea.com.', wa='393894959526', email='info@chiarea.com', lower=False)
C['it']['about']['x'] = dict(h1='Un solo team. <span>Dall’idea al lancio, e dopo.</span>', lead='Design, sviluppo e assistenza nello stesso posto. Chi ti ascolta alla prima chiamata è chi costruisce il tuo software.',
  since='Chiarea nasce dall’esperienza di KAYAN: gestionali e app costruiti ascoltando chi li usa ogni giorno.',
  team_h='Un team piccolo,<br class="hm-br"> che fa tutto in casa.', team_lead='Ogni progetto nasce e cresce nello stesso team. Nessun passaggio di mano: chi ha capito il problema è chi lo risolve.',
  roles=[('Ascoltiamo','Parliamo con chi userà il software, prima di disegnare qualsiasi cosa.'),('Disegniamo','Le schermate, una per una, finché si capiscono al primo sguardo.'),('Sviluppiamo','Scriviamo il codice noi: nessun fornitore in mezzo.'),('Restiamo','Dopo il lancio siamo ancora lì: assistenza, aggiornamenti, modifiche.')],
  val_h='Poche cose. <span>Fatte chiare.</span>', val_p='Quattro regole che valgono per ogni progetto, dal primo schizzo all’assistenza.')
C['en']['about']['x'] = dict(h1='One team. <span>From the idea to launch, and beyond.</span>', lead='Design, development and support in one place. The people who listen on the first call are the ones who build your software.',
  since='Chiarea grows out of the KAYAN experience: management systems and apps built by listening to the people who use them every day.',
  team_h='A small team<br class="hm-br"> that does everything in-house.', team_lead='Every project is born and grows in the same team. No hand-offs: whoever understood the problem is the one who solves it.',
  roles=[('We listen','We talk to the people who will use the software, before designing anything.'),('We design','The screens, one by one, until they’re clear at first glance.'),('We build','We write the code ourselves: no supplier in between.'),('We stay','After launch we’re still there: support, updates, changes.')],
  val_h='Few things. <span>Done clearly.</span>', val_p='Four rules that hold for every project, from the first sketch to support.')
C['it']['about'].update(desc='Chiarea: un solo team per design, sviluppo e assistenza. Software su misura pensato e costruito in casa, tra l’Italia e gli Emirati.')
C['en']['about'].update(desc='Chiarea: one team for design, development and support. Custom software designed and built in-house, between Italy and the UAE.')
C['it']['contact']['x'] = dict(h1='Parliamone. <span>Trenta minuti bastano.</span>', lead='Prenota una chiamata, scrivici su WhatsApp o mandaci un’email: rispondiamo entro un giorno lavorativo.',
  ways=[('Prenota una chiamata','Scegli giorno e ora','Trenta minuti, in video o al telefono. Qui sotto.'),('WhatsApp','+39 389 495 9526','Rispondiamo in italiano, inglese o arabo.'),('Email','info@chiarea.com','Per documenti, capitolati e richieste lunghe.')],
  bk_h='Tre tocchi: giorno, ora, nome.', bk_p='Ci racconti come lavori oggi e cosa vorresti non fare più a mano. Ti diciamo subito se possiamo aiutarti.',
  write_eye='Preferisci scrivere?', write_h='Due righe bastano.', write_p='Raccontaci cosa ti serve: ti rispondiamo noi, non un modulo automatico.', faq_h='Prima di chiamare.')
C['en']['contact']['x'] = dict(h1='Let’s talk. <span>Thirty minutes is enough.</span>', lead='Book a call, write to us on WhatsApp or send an email: we reply within one working day.',
  ways=[('Book a call','Pick a day and time','Thirty minutes, by video or phone. Right below.'),('WhatsApp','+39 389 495 9526','We reply in Italian, English or Arabic.'),('Email','info@chiarea.com','For documents, briefs and longer requests.')],
  bk_h='Three taps: day, time, name.', bk_p='You tell us how you work today and what you’d rather stop doing by hand. We’ll tell you straight away if we can help.',
  write_eye='Prefer to write?', write_h='Two lines are enough.', write_p='Tell us what you need: we answer in person, not an automatic form.', faq_h='Before you call.')
C['it']['contact']['f'] = [C['it']['contact']['f'][0], C['it']['contact']['f'][1], ('attivita','La tua azienda','Di cosa si occupa')]
C['en']['contact']['f'] = [C['en']['contact']['f'][0], C['en']['contact']['f'][1], ('attivita','Your company','What it does')]
C['it']['contact']['faq'] = [(C['it']['contact']['faq'][0][0], 'Dipende da cosa serve. Per i progetti su misura c’è un prezzo a tappe, per iscritto; per i prodotti pronti un canone annuale. Te lo diciamo alla prima chiamata.')] + list(C['it']['contact']['faq'][1:])
C['en']['contact']['faq'] = [(C['en']['contact']['faq'][0][0], 'It depends on what you need. Custom projects have a staged price, in writing; ready-made products have a yearly fee. We tell you on the first call.')] + list(C['en']['contact']['faq'][1:])
C['it']['contact'].update(desc='Prenota una chiamata di 30 minuti, scrivici su WhatsApp o mandaci un’email: rispondiamo entro un giorno lavorativo.')
C['en']['contact'].update(desc='Book a 30-minute call, write to us on WhatsApp or send an email: we reply within one working day.')

C['it']['about']['x']['founder'] = dict(eye='Il fondatore', name='Haytham Abdelhamid', role='Fondatore di Chiarea', langs=('Italiano','English','العربية'),
  h='Chi ti risponde è chi ha costruito <span>il prodotto.</span>',
  p1='Haytham Abdelhamid ha fondato Chiarea dopo aver ideato e costruito KAYAN Fitness e KAYAN Nutri: due piattaforme nate da zero, dal primo schizzo al prodotto in uso.',
  p2='Segue ogni progetto in prima persona: ascolta come lavora il cliente, decide con lui cosa serve davvero e resta il riferimento anche dopo il lancio. Lavora tra l’Italia e gli Emirati, in italiano, inglese e arabo.',
  facts=[('Ruolo','Fondatore'),('Ha costruito','KAYAN Fitness · KAYAN Nutri'),('Lavora in','Italiano · Inglese · Arabo')], b='Parla con Haytham')
C['en']['about']['x']['founder'] = dict(eye='The founder', name='Haytham Abdelhamid', role='Founder of Chiarea', langs=('Italiano','English','العربية'),
  h='The person who answers is the one who built <span>the product.</span>',
  p1='Haytham Abdelhamid founded Chiarea after designing and building KAYAN Fitness and KAYAN Nutri: two platforms created from scratch, from the first sketch to a product in use.',
  p2='He follows every project in person: he listens to how the client works, decides with them what is really needed and remains the point of contact after launch. He works between Italy and the UAE, in Italian, English and Arabic.',
  facts=[('Role','Founder'),('He built','KAYAN Fitness · KAYAN Nutri'),('Works in','Italian · English · Arabic')], b='Talk to Haytham')

# ---------------------------------------------------------------- helpers
def esc(s): return html.escape(s, quote=True)

def href(lang, key):
    return '/' + PAGES[key][0 if lang=='it' else 1]

_ARROW = '<span class="ar" aria-hidden="true">→</span>'
_CAL = icon('<rect x="3.5" y="5" width="17" height="15.5" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/>', 16, 1.8)
_CHEV = icon('<path d="M6 9.5l6 6 6-6"/>', 14, 2)

def _header(lang, key, this_href, other_href):
    s = S[lang]; n = s['nv']; nav = s['nav']
    home = href(lang,'home'); proj = href(lang,'projects'); contact = href(lang,'contact')
    def on(k):
        return ' class="on" aria-current="page"' if k == key else ''
    lang_sw = '<span class="nv-lang"><a class="on" href="' + this_href + '">' + s['this'] + '</a> · <a href="' + other_href + '" hreflang="' + s['olang'] + '">' + s['other'] + '</a></span>'
    cards = ''
    chips = ''
    for k, sector, name, desc in n['prods']:
        if k == 'nutri':
            scr = '<div class="nx-browser nv-scr"><div class="nx-bar" aria-hidden="true"><i></i><i></i><i></i></div><img src="/assets/nutri/dash-conferme.webp" alt="" width="1400" height="695" loading="lazy" decoding="async"></div>'
        else:
            scr = '<img class="nv-scr" src="/assets/fit/dash-home.webp" alt="" width="1200" height="789" loading="lazy" decoding="async">'
        cards += ('<a class="nv-card ' + k + '" href="' + href(lang,k) + '"><div class="nv-card-art"><div class="nv-card-scene">' + scr + '</div><p class="nv-card-tag"><i></i>' + sector + '</p></div>'
                  '<div class="nv-card-copy"><div><b>' + name + '</b><span>' + desc + '</span></div>' + _ARROW + '</div></a>')
        chips += '<a class="' + k + '" href="' + href(lang,k) + '"><i></i>' + name + '</a>'
    prod_on = key in ('projects','nutri','fitness')
    drop = ('<div class="nv-drop"><a class="nv-link' + (' on' if prod_on else '') + '" href="' + proj + '">' + nav['projects'] + '<span class="nv-count">2</span></a>'
            '<button class="nv-chev" type="button" aria-expanded="false" aria-controls="nv-mega" aria-label="' + n['open_p'] + '">' + _CHEV + '</button>'
            '<div class="nv-mega" id="nv-mega"><div class="nv-mega-in"><div class="nv-mega-lead"><div><p class="k">' + nav['projects'] + '</p><p class="h">' + n['mega_h'] + '</p></div>'
            '<div class="nv-mega-b"><a class="a" href="' + proj + '">' + n['all'] + _ARROW + '</a><a class="b" href="' + proj + '#studio">' + n['live'] + _ARROW + '</a></div></div>' + cards + '</div></div></div>')
    links = ('<a class="nv-link" href="' + home + '#cosa">' + n['services'] + '</a>' + drop
             + '<a class="nv-link"' + on('about').replace(' class="on"','') + ' href="' + href(lang,'about') + '"' + (' data-on' if key == 'about' else '') + '>' + nav['about'] + '</a>'
             + '<a class="nv-link"' + (' data-on' if key == 'contact' else '') + ' href="' + contact + '">' + nav['contact'] + '</a>')
    def row(i, label, url, extra=''):
        return '<div class="nv-row"><a href="' + url + '"><span class="n">0' + str(i) + '</span><span class="t">' + label + '</span>' + _ARROW + '</a>' + extra + '</div>'
    sheet = ('<div class="nv-sheet" id="nv-sheet"><nav class="nv-rows" aria-label="' + n['menu'] + '">'
             + row(1, n['services'], home + '#cosa') + row(2, nav['projects'], proj, '<div class="nv-chips">' + chips + '</div>')
             + row(3, nav['about'], href(lang,'about')) + row(4, nav['contact'], contact) + '</nav>'
             '<div class="nv-sheet-b"><a class="btn light" href="' + contact + '#prenota" data-book>' + _CAL + s['bk']['cta'] + '</a><a class="btn ghost-light" href="https://wa.me/' + WA + '" target="_blank" rel="noopener">' + I['wa'] + s['wa_label'] + '</a>'
             '<div class="nv-sheet-f"><a href="mailto:info@chiarea.com">info@chiarea.com</a>' + lang_sw + '</div></div></div>')
    burger = ('<button class="nv-burger" type="button" aria-label="' + n['menu'] + '" aria-expanded="false" aria-controls="nv-sheet"><i></i><i></i></button>')
    return ('<header class="nv' + (' dark' if key == 'home' else '') + '"><div class="nv-bar"><div class="nv-pill">'
            '<a class="logo" href="' + home + '" aria-label="Chiarea">' + MARK.format(sw=2.8) + '<span>chiarea</span></a>'
            '<nav class="nv-links" aria-label="' + n['menu'] + '">' + links + '</nav>'
            '<div class="nv-right">' + lang_sw + '<a class="nv-cta" href="' + contact + '#prenota" data-book="pop">' + _CAL + s['bk']['cta'] + '</a>' + burger + '</div>'
            '</div></div>' + sheet + '</header>')

def shell(lang, key, t, body, extra_head=''):
    s = S[lang]; depth = ''  # absolute paths everywhere
    nav = ''.join(f'<a href="{href(lang,k)}"{" class=on" if k==key else ""}>{s["nav"][k]}</a>' for k in NAV)
    it_href, en_href = href('it',key), href('en',key)
    this_href = it_href if lang=='it' else en_href
    other_href = en_href if lang=='it' else it_href
    def _fl(keys):
        return ''.join('<a href="' + href(lang,k) + '">' + s['nav'][k] + '</a>' for k in keys)
    foot_places = ''.join('<span>' + x + '</span>' for x in s['foot_places'])
    fc = s['foot_cols']
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(t['title'])}</title>
<meta name="description" content="{esc(t['desc'])}">
<meta name="theme-color" content="#1A1F26">
<link rel="canonical" href="https://chiarea.com{this_href}">
<link rel="alternate" hreflang="it" href="https://chiarea.com{it_href}">
<link rel="alternate" hreflang="en" href="https://chiarea.com{en_href}">
<link rel="alternate" hreflang="x-default" href="https://chiarea.com{it_href}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta property="og:title" content="{esc(t['title'])}"><meta property="og:description" content="{esc(t['desc'])}"><meta property="og:type" content="website"><meta property="og:url" content="https://chiarea.com{this_href}"><meta property="og:image" content="https://chiarea.com/assets/icon-1024.png">
<link rel="preload" href="/assets/fonts/Lufga-Light.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/Lufga-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/site.css">{extra_head}
<script>document.documentElement.className+=' js'</script>
</head>
<body class="pg-{key}">
<a class="skip" href="#main">{'Vai al contenuto' if lang=='it' else 'Skip to content'}</a>
{_header(lang, key, this_href, other_href)}
<main id="main">
{body}
</main>
<footer><div class="wrap">
  <div class="foot-top">
    <div class="foot-brand"><a class="logo" href="{href(lang,'home')}">{MARK.format(sw=3)}<span>chiarea</span></a><p>{s['foot_note']}</p><div class="foot-places">{foot_places}</div></div>
    <nav class="foot-nav" aria-label="{fc[0]}"><p class="foot-k">{fc[0]}</p>{_fl(['nutri','fitness','projects'])}</nav>
    <nav class="foot-nav" aria-label="{fc[1]}"><p class="foot-k">{fc[1]}</p>{_fl(['about','contact','privacy'])}</nav>
    <div class="foot-contact"><p class="foot-k">{fc[2]}</p><a class="wa" href="https://wa.me/{WA}" target="_blank" rel="noopener">{I['wa']}+39 389 495 9526</a><a href="mailto:info@chiarea.com">info@chiarea.com</a><span>{s['foot_city']}</span></div>
  </div>
  <div class="foot-bottom"><span>{s['foot_copy']}</span><span class="foot-lang"><a class="on" href="{this_href}">{s['this']}</a> · <a href="{other_href}" hreflang="{s['olang']}">{s['other']}</a></span></div>
</div></footer>
<script type="application/json" id="bk-i18n">{json.dumps(s["bk"], ensure_ascii=False)}</script>
<script src="/js/site.js"></script><script src="/js/booking.js" defer></script>
</body>
</html>
'''

def band(lang):
    s = S[lang]
    trust = ''.join('<span>' + x + '</span>' for x in s['band_trust'])
    return f'''<section class="band"><div class="wrap">
  <p class="band-eye"><span class="dot"></span>{s['band_eye']}</p>
  <div><h2>{s['band_h']}</h2><p>{s['band_p']}</p></div>
  <div class="band-actions">{_book_btn(lang, s['band_b'])}<a class="btn ghost-light" href="https://wa.me/{WA}" target="_blank" rel="noopener">{I['wa']}{s['wa_label']}</a></div>
  <div class="band-trust">{trust}</div>
</div></section>'''

def page_hero(t, lang, img=None, alt='', buttons=None):
    btns = ''.join(buttons or [])
    media = f'<div class="hero-shot"><img src="/assets/shots/{img}" alt="{esc(alt)}" width="1600" height="1000" loading="eager"></div>' if img else ''
    return f'''<section class="phero{' with-shot' if img else ''}"><div class="wrap">
  <div class="hero-copy"><p class="eyebrow">{t['eyebrow']}</p><h1>{t['h1']}</h1><p class="lead muted">{t['lead']}</p>{('<div class="hero-actions">'+btns+'</div>') if btns else ''}</div>
  {media}
</div></section>'''

# ---------------------------------------------------------------- pages
def try_teaser(lang, key):
    g = TRY[lang]; t = g[key]
    cols = [('#2E8B7A','Salvia'),('#3F5873','Blu'),('#7A4E9E','Prugna'),('#C2410C','Terracotta'),('#1A1F26','Inchiostro')]
    sws = ''.join(f'<button type="button" class="sw{" on" if i==0 else ""}" data-color="{c}" style="background:{c}" aria-label="{n}"></button>' for i,(c,n) in enumerate(cols))
    rows = ''.join(f'<div class="vrow"><span class="vt">{h}</span><span><b>{n}</b><br><span class="vs">{d}</span></span><span class="vst ok">{st}</span></div>' for h,n,d,st in t['rows'])
    return f"""
<section class="section studio teaser" id="studio"><div class="wrap">
  <div class="cfg">
    <div class="cfg-copy"><p class="eyebrow">{g['eye']}</p><h2>{g['pre']}<span class="acc" data-name>{t['default']}</span>{t['post']}</h2><p class="lead muted">{t['p']}</p>
      <div class="cfg-form card">
        <label class="full"><span>{t['f']}</span><input id="studioName" type="text" placeholder="{t['ph']}" autocomplete="organization" maxlength="32"></label>
        <div class="swatches full"><span>{g['c']}</span><div>{sws}</div></div>
      </div>
      <p><a class="btn" href="{href(lang,'projects')}">{g['b']} →</a></p></div>
    <div class="dash">
      <div class="dash-head"><span class="ini" data-initial>{t['default'].split()[-1][0].upper()}</span><div><b data-name>{t['default']}</b><span class="muted" data-cityline>{g['today']}</span></div></div>
      <div class="day"><div class="day-head"><b>{t['day']}</b></div>{rows}</div>
    </div>
  </div>
</div></section>"""

def _ln(w, c='#E2E6E4'):
    return f'<span class="sv-ln" style="width:{w}%;background:{c}"></span>'

_SVBAR = '<div class="sv-bar"><i></i><i></i><i></i></div>'

def _sv_art(kind, L):
    if kind == 'gest':
        rows = ''.join(f'<div class="sv-row"><span class="t">{h}</span>{_ln(w,"#C9D1CE")}<span class="s" style="color:{c}">{L[k]}</span></div>'
                       for h,w,c,k in [('09:00',70,'#23705F','ok'),('10:00',55,'#23705F','ok'),('11:00',80,'#C2410C','wait'),('12:30',45,'#3F5873','inv')])
        side = _ln(70,'#1A1F26')+_ln(85)+_ln(60)+_ln(75)+_ln(50)
        return f'<div class="sv-gest"><div class="sv-side">{side}</div><div class="sv-rows">{rows}</div></div>'
    if kind == 'ux':
        sw = ''.join(f'<span style="background:{c}"></span>' for c in ('#2E8B7A','#FBFBF9','#7FC4B5','#3F5873'))
        return (f'<div class="sv-ux"><div class="sv-wire"><span class="b"></span>{_ln(80,"#5B6670")}{_ln(60,"#5B6670")}<span class="c"></span></div>'
                f'<span class="sv-arrow">→</span><div class="sv-wire done"><span class="b"></span>{_ln(80,"#1A1F26")}{_ln(60,"#C9D1CE")}<span class="c"></span></div>'
                f'<div class="sv-sw">{sw}</div></div>')
    if kind == 'app':
        return f'<div class="sv-phone"><span class="n"></span><span class="h"></span>{_ln(85)}{_ln(60)}<span class="c"></span></div>'
    if kind == 'portal':
        rows = ''.join(f'<div class="sv-doc"><span></span>{_ln(w,"#C9D1CE")}</div>' for w in (70,55,62))
        return f'<div class="sv-win" style="max-width:250px">{_SVBAR}<div class="sv-docs">{rows}</div></div>'
    if kind == 'cal':
        on = {3:'#E3F0EC',9:'#2E8B7A',10:'#2E8B7A',12:'#E3F0EC',17:'#2E8B7A',19:'#E3F0EC',22:'#E3F0EC'}
        return '<div class="sv-cal">' + ''.join(f'<span style="background:{on.get(i,"#F2F4F3")}"></span>' for i in range(28)) + '</div>'
    if kind == 'auto':
        pills = [(L['a1'],''),(L['a2'],' tint'),(L['a3'],''),('WhatsApp',' dark')]
        return '<div class="sv-flow">' + '<span class="sv-dash"></span>'.join(f'<span class="sv-pill{c}">{t}</span>' for t,c in pills) + '</div>'
    return (f'<div class="sv-win" style="max-width:300px">{_SVBAR}<div class="sv-site"><div>{_ln(90,"#1A1F26")}{_ln(70,"#1A1F26")}{_ln(55,"#C9D1CE")}<span class="c"></span></div><span class="i"></span></div></div>')

_CHIP_ICONS = ('M5 12.5l4 4 10-10', 'M7 3.5h7l4 4v13H7zM14 3.5v4h4', 'M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15zM10 20.5h4')
_CHIP_SVG = [icon('<path d="'+d+'"/>', 16, 2) for d in _CHIP_ICONS]
_SV_LAYOUT = [('gest','w7 tall',''),('ux','w5 tall',' dark'),('app','',''),('portal','',''),('cal','',''),('auto','w7 low',''),('site','w5 low','')]

_WHY_ICONS = ('<rect x="3.5" y="4.5" width="17" height="15" rx="3"/><path d="M3.5 9.5h17M8 14h5"/>',
              '<path d="M12 3.5l2.5 5 5.5.8-4 3.9.9 5.5-4.9-2.6-4.9 2.6.9-5.5-4-3.9 5.5-.8z"/>',
              '<path d="M8.5 8L4.5 12l4 4M15.5 8l4 4-4 4M13.5 5.5l-3 13"/>',
              '<path d="M12 3.5l7 2.8v5.2c0 4.3-2.9 7.6-7 9-4.1-1.4-7-4.7-7-9V6.3z"/><path d="M9 12l2.2 2.2L15 10.4"/>')
_ST_CHECK = icon('<path d="M5 12.5l4 4 10-10"/>', 12, 2.6)

def _st_art(i, L):
    if i == 0:
        return ('<div class="st-chat"><div class="a">' + _ln(90,'#C9D1CE') + _ln(60,'#C9D1CE') + '</div><div class="b">' + _ln(85,'#5B6670') + _ln(50,'#5B6670') + '</div><span class="st-pill">30 min</span></div>')
    if i == 1:
        rows = ''.join('<div class="st-row"><span></span>' + _ln(w,'#C9D1CE') + '</div>' for w in (70,52,64))
        return '<div class="st-demo"><div class="sv-win">' + _SVBAR + '<div class="st-rows">' + rows + '</div></div><span class="st-tag">' + L['data'] + '</span></div>'
    if i == 2:
        out = ''
        for n,(cls,lab) in enumerate((('ok',L['s1']),('now',L['s2']),('',L['s3']))):
            out += '<div class="st-tp ' + cls + '"><span class="d">' + (_ST_CHECK if cls == 'ok' else '') + '</span><div><b>' + L['stage'] + ' ' + str(n+1) + '</b><i></i></div><small>' + lab + '</small></div>'
        return '<div class="st-tappe">' + out + '</div>'
    return '<div class="st-stay"><div class="ring"><span>7/7</span><i></i></div><div class="st-chips"><span>' + L['c1'] + '</span><span>' + L['c2'] + '</span></div></div>'

def p_home(lang, t):
    stats = ''.join(f'<div><p class="n">{n}</p><p>{d}</p></div>' for n,d in t['stats'])
    chips = ''.join(f'<div class="hm-chip c{i+1}"><span class="ic">{_CHIP_SVG[i]}</span><span><b>{h}</b><small>{d}</small></span></div>' for i,(h,d) in enumerate(t['chips']))
    what = ''.join(f'<a class="hm-sv {cls}{dark}" data-rv href="{href(lang,"contact")}"><p class="hm-sv-top"><span>0{i+1} · {lab}</span><i aria-hidden="true">→</i></p><div class="hm-sv-art" aria-hidden="true">{_sv_art(kind, t["sv_l"])}</div><div class="hm-sv-copy"><h3>{h}</h3><p>{d}</p></div></a>'
                   for i,((kind,cls,dark),(lab,h,d)) in enumerate(zip(_SV_LAYOUT, t['what'])))
    a = t['art_alt']
    cases = []
    for i,(k,sector,h,d,tags,m) in enumerate(t['proofs']):
        tg = ''.join(f'<span>{x}</span>' for x in tags)
        if k == 'nutri':
            art = (f'<div class="nx-browser hm-case-scr"><div class="nx-bar" aria-hidden="true"><i></i><i></i><i></i></div><img src="/assets/nutri/dash-conferme.webp" alt="{esc(t["case_alt"][0])}" width="1400" height="695" loading="lazy" decoding="async"></div>'
                   f'<div class="hm-ph hm-case-ph"><img src="/assets/nutri/app-oggi.webp" alt="{esc(t["case_alt"][1])}" width="460" height="1000" loading="lazy" decoding="async"></div>')
        else:
            art = (f'<img class="hm-case-scr" src="/assets/fit/dash-home.webp" alt="{esc(t["case_alt"][2])}" width="1200" height="789" loading="lazy" decoding="async">'
                   f'<img class="hm-case-ph" src="/assets/fit/app-home.webp" alt="{esc(t["case_alt"][3])}" width="560" height="1184" loading="lazy" decoding="async">')
        cases.append(f'<a class="hm-case {k}" data-rv href="{href(lang,k)}"><div class="hm-case-art"><div class="hm-case-scene">{art}</div><p class="hm-case-tag"><i></i>{sector}</p></div>'
                     f'<div class="hm-case-copy"><div class="hm-case-h"><h3>{h}</h3><p>{t["case_l"]} 0{i+1}</p></div><p>{d}</p><div class="hm-tags">{tg}</div><span class="more">{m} →</span></div></a>')
    steps = ''.join('<div class="hm-st' + (' dark' if i == 3 else '') + '" data-rv style="--rv:' + str(i) + '"><div class="hm-st-top"><p>' + lab + '</p><p class="n">0' + str(i+1) + '</p></div><div class="hm-sv-art" aria-hidden="true">' + _st_art(i, t['st_l']) + '</div><div class="hm-sv-copy"><h3>' + h + '</h3><p>' + d + '</p></div></div>'
                    for i,(lab,h,d) in enumerate(t['steps']))
    why = ''.join('<div class="hm-why-card" data-rv style="--rv:' + str(i) + '"><div class="hm-why-top"><span class="ic">' + icon(_WHY_ICONS[i], 21, 1.7) + '</span><p>0' + str(i+1) + '</p></div><h3>' + h + '</h3><p>' + d + '</p></div>' for i,(h,d) in enumerate(t['why']))
    body = f"""
<section class="hm-hero">
<div class="wrap hm-hero-copy"><p class="hm-eye"><span class="dot"></span>{t['eyebrow']}</p><h1>{t['h1']}</h1><p class="hm-lead">{t['lead']}</p>
  <div class="hero-actions">{_book_btn(lang, S[lang]['bk']['cta'])}<a class="btn ghost-light" href="{href(lang,'projects')}">{t['b2']}</a></div></div>
<div class="hm-stage-wrap"><div class="hm-stage" data-parallax>
  <div class="hm-glow" aria-hidden="true"></div>
  <div class="hm-scene">
    <img class="hm-s-l" src="/assets/fit/dash-home.webp" alt="{esc(a[0])}" width="1200" height="789">
    <div class="nx-browser hm-s-r"><div class="nx-bar" aria-hidden="true"><i></i><i></i><i></i></div><img src="/assets/nutri/dash-fatture.webp" alt="{esc(a[1])}" width="1130" height="840"></div>
    <div class="nx-browser hm-s-c"><div class="nx-bar" aria-hidden="true"><i></i><i></i><i></i></div><img src="/assets/nutri/dash-agenda.webp" alt="{esc(a[2])}" width="1130" height="840" fetchpriority="high"></div>
    <img class="hm-s-p1" src="/assets/fit/app-home.webp" alt="{esc(a[3])}" width="560" height="1184">
    <div class="hm-ph hm-s-p2"><img src="/assets/nutri/app-conferma.webp" alt="{esc(a[4])}" width="460" height="1000"></div>
  </div>
  {chips}
</div></div>
<div class="wrap"><div class="hm-stats">{stats}</div></div></section>
<section class="section" id="cosa"><div class="wrap">
  <div class="hm-head"><div class="section-head"><p class="eyebrow">{t['what_eye']}</p><h2>{t['what_h']}</h2></div><p class="lead muted">{t['what_p']}</p></div>
  <div class="hm-bento">{what}</div>
</div></section>
<section class="section hm-proofs"><div class="wrap">
  <div class="hm-head"><div class="section-head"><p class="eyebrow">{t['proof_eye']}</p><h2>{t['proof_h']}</h2></div><p class="lead">{t['proof_p']}</p></div>
  <div class="hm-proof-grid">{''.join(cases)}</div>
  <div class="hm-next"><span class="plus" aria-hidden="true">+</span>
    <div><p class="k">{t['case_l']} 03</p><h3>{t['next_h']}</h3><p>{t['next_p']}</p></div>
    <div class="hm-next-b"><a class="btn light" href="{href(lang,'projects')}">{t['proof_b']}</a><a class="btn ghost-light" href="{href(lang,'contact')}">{t['next_b2']}</a></div></div>
</div></section>
<section class="section tinta"><div class="wrap">
  <div class="hm-head"><div class="section-head"><p class="eyebrow">{t['met_eye']}</p><h2>{t['met_h']}</h2></div><p class="lead muted">{t['met_p']}</p></div>
  <div class="hm-steps">{steps}</div>
</div></section>
<section class="section"><div class="wrap hm-why">
  <div class="hm-why-panel"><div class="hm-why-mark" aria-hidden="true">{MARK.format(sw=2.2)}</div>
    <p class="hm-eye"><span class="dot"></span>{t['why_eye']}</p>
    <div><h2>{t['why_h']}</h2><p>{t['why_lead']}</p></div></div>
  <div class="hm-why-list">{why}</div>
</div></section>
{band(lang)}"""
    return shell(lang,'home',t,body)

def p_product(lang, key, t):
    chips = ''.join(f'<span>{c}</span>' for c in t['chips'])
    feats = ''.join(f'''<div class="feat{' rev' if i%2 else ''}">
  <div class="feat-copy"><h2>{h}</h2><p>{d}</p></div>
  <div class="feat-shot"><img src="/assets/shots/{img}" alt="{esc(alt)}" loading="lazy"></div>
</div>''' for i,(h,d,img,alt) in enumerate(t['feats']))
    phones = ''.join(f'<figure><img src="/assets/shots/{img}" alt="{esc(alt)}" loading="lazy"><figcaption>{alt}</figcaption></figure>' for img,alt in t['app_shots'])
    more = ''.join(f'<div><h3>{h}</h3><p>{d}</p></div>' for h,d in t['more'])
    body = page_hero(t, lang, t['hero_img'], t['hero_alt'], [f'<a class="btn" href="{href(lang,"contact")}">{t["b1"]}</a>', f'<a class="btn ghost" href="https://wa.me/{WA}" target="_blank" rel="noopener">{t["b2"]}</a>'])
    body += f'''
<div class="strip"><div class="wrap chips">{chips}</div></div>
<section class="section feats"><div class="wrap">{feats}</div></section>
<section class="section app{' app-dark' if key=='fitness' else ''}"><div class="wrap">
  <div class="section-head"><p class="eyebrow">{t['app_eye']}</p><h2>{t['app_h']}</h2><p class="lead">{t['app_p']}</p></div>
  <div class="phones">{phones}</div>
</div></section>
<section class="section tinta"><div class="wrap">
  <div class="section-head"><h2>{t['more_h']}</h2></div>
  <div class="why-list four">{more}</div>
</div></section>
{band(lang)}'''
    return shell(lang,key,t,body)

def p_custom(lang, t):
    to = href(lang,'home')
    return f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>Chiarea</title><meta name="robots" content="noindex"><link rel="canonical" href="https://chiarea.com{to}"><meta http-equiv="refresh" content="0; url={to}"></head><body><a href="{to}">Chiarea</a></body></html>'

_ROLE_ICONS = ('<path d="M20.5 11.8a8.5 8.5 0 0 1-12.6 7.4L3.5 20.5l1.3-4.2A8.5 8.5 0 1 1 20.5 11.8z"/>',
               '<rect x="3.5" y="4.5" width="17" height="15" rx="3"/><path d="M3.5 9.5h17M8 14h5"/>',
               '<path d="M8.5 8L4.5 12l4 4M15.5 8l4 4-4 4M13.5 5.5l-3 13"/>',
               '<path d="M4.5 12a7.5 7.5 0 0 1 13-5M19.5 12a7.5 7.5 0 0 1-13 5M17.5 3.5V7H14M6.5 20.5V17H10"/>')
_VAL_ICONS = ('<path d="M5 12.5l4 4 10-10"/>', '<path d="M12 3.5l2.5 5 5.5.8-4 3.9.9 5.5-4.9-2.6-4.9 2.6.9-5.5-4-3.9 5.5-.8z"/>',
              '<path d="M20.5 11.8a8.5 8.5 0 0 1-12.6 7.4L3.5 20.5l1.3-4.2A8.5 8.5 0 1 1 20.5 11.8z"/>', '<path d="M7 3.5h7l4 4v13H7zM14 3.5v4h4M10 13h5M10 16.5h5"/>')

def _book_btn(lang, label, cls='btn light'):
    return '<a class="' + cls + '" href="' + href(lang,'contact') + '#prenota" data-book>' + _CAL + label + '</a>'

def p_about(lang, t):
    s = S[lang]; x = t['x']
    facts = ''.join('<div class="ab-fact" data-rv style="--rv:' + str(i) + '"><div><p>' + k + '</p><p class="n">0' + str(i+1) + '</p></div><p class="v">' + v + '</p></div>' for i,(k,v) in enumerate(t['facts']))
    roles = ''.join('<div class="hm-why-card' + (' dark' if i == 3 else '') + '" data-rv style="--rv:' + str(i) + '"><div class="hm-why-top"><span class="ic">' + icon(_ROLE_ICONS[i], 21, 1.7) + '</span><p>0' + str(i+1) + '</p></div><h3>' + h + '</h3><p>' + d + '</p></div>' for i,(h,d) in enumerate(x['roles']))
    vals = ''.join('<div class="hm-why-card" data-rv style="--rv:' + str(i) + '"><div class="hm-why-top"><span class="ic">' + icon(_VAL_ICONS[i], 21, 1.7) + '</span><p>0' + str(i+1) + '</p></div><h3>' + h + '</h3><p>' + d + '</p></div>' for i,(h,d) in enumerate(t['vals']))
    places = ''.join('<span>' + p + '</span>' for p in s['foot_places'])
    f = x['founder']
    body = ('<div class="pp"><section class="hm-hero pp-hero"><div class="wrap hm-hero-copy"><p class="hm-eye"><span class="dot"></span>' + t['eyebrow'] + '</p><h1>' + x['h1'] + '</h1><p class="hm-lead">' + x['lead'] + '</p></div>'
            '<div class="hm-stage-wrap"><div class="hm-stage ab-stage"><div class="hm-glow" aria-hidden="true"></div><div class="ab-facts">' + facts + '</div>'
            '<div class="ab-since"><b>2026</b><i></i><span>' + x['since'] + '</span></div></div></div></section>'
            '<section class="section ab-founder-sec"><div class="wrap ab-founder"><div class="ab-f-card" data-rv><div class="hm-why-mark" aria-hidden="true">' + MARK.format(sw=2.2) + '</div>'
            '<p class="hm-eye"><span class="dot"></span>' + f['eye'] + '</p><div class="ab-f-id"><span class="ab-f-mono" aria-hidden="true">HA</span><div><p class="n">' + f['name'] + '</p><p class="r">' + f['role'] + '</p></div></div>'
            '<div class="ab-f-langs">' + ''.join('<span>' + l + '</span>' for l in f['langs']) + '</div></div>'
            '<div class="ab-f-copy"><h2>' + f['h'] + '</h2><p class="lead">' + f['p1'] + '</p><p class="lead muted">' + f['p2'] + '</p>'
            '<div class="ab-f-facts">' + ''.join('<div><p>' + k + '</p><p>' + v + '</p></div>' for k, v in f['facts']) + '</div>'
            '<div class="ab-f-b">' + _book_btn(lang, f['b'], 'btn') + '<a class="btn ghost" href="https://wa.me/' + WA + '" target="_blank" rel="noopener">' + I['wa'] + s['wa_label'] + '</a></div></div></div></section>'
            '<section class="section"><div class="wrap"><div class="hm-head"><div class="section-head"><p class="eyebrow">' + t['role'] + '</p><h2>' + x['team_h'] + '</h2></div><p class="lead muted">' + x['team_lead'] + '</p></div>'
            '<div class="ab-roles">' + roles + '</div><div class="ab-where"><div>' + places + '</div><p>' + t['team_p'] + '</p></div></div></section>'
            '<section class="section tinta"><div class="wrap hm-why"><div class="hm-why-panel"><div class="hm-why-mark" aria-hidden="true">' + MARK.format(sw=2.2) + '</div><p class="hm-eye"><span class="dot"></span>' + t['val_h'] + '</p><div><h2>' + x['val_h'] + '</h2><p>' + x['val_p'] + '</p></div></div>'
            '<div class="hm-why-list">' + vals + '</div></div></section>' + band(lang) + '</div>')
    return shell(lang,'about',t,body)

def p_contact(lang, t):
    s = S[lang]; x = t['x']
    fields = ''.join('<label>' + lab + '<input type="text" name="' + n + '" data-label="' + lab + '" placeholder="' + ph + '"></label>' for n,lab,ph in t['f'])
    n, lab, ph = t['f_msg']
    fields += '<label>' + lab + '<textarea name="' + n + '" data-label="' + lab + '" rows="4" placeholder="' + ph + '"></textarea></label>'
    faq = ''.join('<details' + (' open' if i == 0 else '') + '><summary><span>0' + str(i+1) + '</span>' + q + '</summary><p>' + a + '</p></details>' for i,(q,a) in enumerate(t['faq']))
    w = x['ways']
    ways = ('<a class="ct-way on" href="#prenota"><div><p>' + w[0][0] + '</p><p>01</p></div><p class="h">' + w[0][1] + '</p><p class="d">' + w[0][2] + '</p></a>'
            '<a class="ct-way" href="https://wa.me/' + WA + '" target="_blank" rel="noopener"><div><p>' + w[1][0] + '</p><p>02</p></div><p class="h">' + w[1][1] + '</p><p class="d">' + w[1][2] + '</p></a>'
            '<a class="ct-way" href="mailto:' + t['mail'] + '"><div><p>' + w[2][0] + '</p><p>03</p></div><p class="h">' + w[2][1] + '</p><p class="d">' + w[2][2] + '</p></a>')
    body = ('<div class="pp"><section class="hm-hero pp-hero ct-hero"><div class="wrap hm-hero-copy"><p class="hm-eye"><span class="dot"></span>' + t['eyebrow'] + '</p><h1>' + x['h1'] + '</h1><p class="hm-lead">' + x['lead'] + '</p></div>'
            '<div class="wrap"><div class="ct-ways">' + ways + '</div></div>'
            '<div class="hm-stage-wrap ct-stage-wrap" id="prenota"><div class="ct-stage"><div class="ct-stage-head"><div><p class="hm-eye"><span class="dot"></span>' + s['bk']['cta'] + '</p><h2>' + x['bk_h'] + '</h2></div><p>' + x['bk_p'] + '</p></div>'
            '<div class="bk" data-booking><noscript><p class="bk-nojs">' + s['bk']['nojs'] + '</p></noscript></div></div></div></section>'
            '<section class="section"><div class="wrap ct-grid"><div class="ct-col"><div class="section-head"><p class="eyebrow">' + x['write_eye'] + '</p><h2>' + x['write_h'] + '</h2><p class="lead muted">' + x['write_p'] + '</p></div>'
            '<form data-wa="' + WA + '" data-intro="' + esc(t['f_intro']) + '">' + fields + '<div class="ct-send"><button class="btn" type="submit">' + t['f_btn'] + '</button><p class="form-note">' + t['f_note'] + '</p></div></form></div>'
            '<div class="ct-col"><div class="section-head"><p class="eyebrow">' + t['faq_h'] + '</p><h2>' + x['faq_h'] + '</h2></div><div class="ct-faq">' + faq + '</div></div></div></section></div>')
    return shell(lang,'contact',t,body)

def p_privacy(lang, t):
    secs = ''.join(f'<h2>{h}</h2><p>{d}</p>' for h,d in t['sections'])
    body = f'''<section class="prose"><div class="wrap"><p class="eyebrow">{t['eyebrow']}</p><h1>{t['h1']}</h1><p class="muted small">{t['updated']}</p>{secs}</div></section>'''
    return shell(lang,'privacy',t,body, '<meta name="robots" content="noindex">')

_DIM = {'fit/dash':(1200,789),'fit/app':(560,1184),'nutri/app':(460,1000),'nutri/dash-agenda':(1130,840),'nutri/dash-clinica':(1130,840),'nutri/dash-conferme':(1400,695),'nutri/dash-fatture':(1130,840),'nutri/dash-oggi':(1393,1000),'nutri/dash-panoramica':(1400,873),'nutri/dash-paziente':(1130,860),'nutri/dash-piano':(966,933),'nutri/dash-richieste':(1400,518),'nutri/dash-whatsapp':(1400,956)}
_PDIR = {'nutri':'nutri','fitness':'fit'}

def _pimg(key, name, alt='', cls='', extra='loading="lazy" decoding="async"'):
    d = _PDIR[key]
    w, h = _DIM.get(d + '/' + name) or _DIM[d + '/' + name.split('-')[0]]
    c = (' class="' + cls + '"') if cls else ''
    return '<img' + c + ' src="/assets/' + d + '/' + name + '.webp" alt="' + esc(alt) + '" width="' + str(w) + '" height="' + str(h) + '" ' + extra + '>'

def _pdash(key, name, alt='', cls='', extra='loading="lazy" decoding="async"', attr=''):
    if key == 'nutri':
        return '<div class="nx-browser pp-d ' + cls + '"><div class="nx-bar" aria-hidden="true"><i></i><i></i><i></i></div>' + _pimg(key, name, alt, '', extra + attr) + '</div>'
    return _pimg(key, name, alt, 'pp-d ' + cls, extra + attr)

def _pphone(key, name, alt='', cls='', extra='loading="lazy" decoding="async"', attr=''):
    if key == 'nutri':
        return '<div class="hm-ph pp-p ' + cls + '">' + _pimg(key, name, alt, '', extra + attr) + '</div>'
    return _pimg(key, name, alt, 'pp-p ' + cls, extra + attr)

def _pp_band(lang, eye, h, p, b, name_html=''):
    s = S[lang]
    trust = ''.join('<span>' + x + '</span>' for x in s['demo_trust'])
    return ('<section class="band"><div class="wrap"><p class="band-eye"><span class="dot"></span>' + eye + '</p><div><h2>' + h + '</h2><p>' + p + '</p></div>'
            '<div class="band-actions">' + _book_btn(lang, b) + '<a class="btn ghost-light" href="https://wa.me/' + WA + '" target="_blank" rel="noopener">' + I['wa'] + s['wa_label'] + '</a></div>'
            '<div class="band-trust">' + trust + '</div></div></section>')

def p_prod(lang, key, t):
    s = S[lang]; nutri = key == 'nutri'
    x = t['x']
    # hero
    eager = 'fetchpriority="high"'
    sc = x['scene']
    scene = (_pdash(key, sc[0], x['alts'][0], 'pp-s-l', '') + _pdash(key, sc[1], x['alts'][1], 'pp-s-r', '') + _pdash(key, sc[2], x['alts'][2], 'pp-s-c', eager)
             + _pphone(key, sc[3], x['alts'][3], 'pp-s-p1', '') + _pphone(key, sc[4], x['alts'][4], 'pp-s-p2', ''))
    chips = ''.join('<div class="hm-chip c' + str(i+1) + '"><span class="ic">' + _CHIP_SVG[i] + '</span><span><b>' + h + '</b><small>' + d + '</small></span></div>' for i,(h,d) in enumerate(x['chips']))
    facts = ''.join('<div><p class="k">' + k + '</p><p>' + v + '</p></div>' for k, v in t['facts'])
    h1 = t['h1'].split('<br>')
    h1 = ' '.join(h1[:-1]) + ' <span>' + h1[-1] + '</span>'
    hero = ('<section class="hm-hero pp-hero"><div class="wrap hm-hero-copy"><p class="pp-crumb"><a href="' + href(lang,'projects') + '">' + s['nav']['projects'] + '</a><i>/</i><span class="dot"></span><b>' + t['eyebrow'] + '</b></p>'
            '<h1>' + h1 + '</h1><p class="hm-lead">' + x['lead'] + '</p>'
            '<div class="hero-actions"><a class="btn light" href="#giro">' + t['b1'] + '</a><a class="btn ghost-light" href="#provalo">' + t['b2'] + '</a></div></div>'
            '<div class="hm-stage-wrap"><div class="hm-stage" data-parallax><div class="hm-glow" aria-hidden="true"></div><div class="hm-scene">' + scene + '</div>' + chips + '</div></div>'
            '<div class="wrap"><div class="pp-facts">' + facts + '</div></div></section>')
    # journey (scroll)
    steps = ''; views = ''; dots = ''
    n = len(t['steps'])
    for i, st in enumerate(t['steps']):
        if nutri:
            when, label, title, text, see_a, see_b, section, app, dash, flow = st[1], st[2], st[3], st[4], st[5], st[6], st[7], st[8], st[9], st[10]
            la, lb = t['g_studio'], t['g_paz']
            direction = t['to_app'] if flow == 'app' else t['to_studio']
            app_alt, dash_alt = st[11], st[12]
        else:
            when, label, title, text, see_b, see_a, section, app, dash, app_alt, dash_alt = st
            la, lb = t['g_staff'], t['g_socio']
            direction = x['dir']
        on = ' on' if i == 0 else ''
        steps += ('<article class="pp-step' + on + '" data-i="' + str(i) + '"><div class="pp-step-top"><p>' + when + ' · ' + label + '</p><p class="n">0' + str(i+1) + '</p></div>'
                  '<div class="pp-step-shot" aria-hidden="true">' + _pphone(key, app, '') + '</div>'
                  '<h3>' + title + '</h3><p class="pp-step-t">' + text + '</p>'
                  '<dl class="pp-sees"><div><dt>' + lb + '</dt><dd>' + see_b + '</dd></div><div><dt>' + la + '</dt><dd>' + see_a + '</dd></div></dl>'
                  '<p class="pp-dir">' + direction + '</p></article>')
        views += ('<div class="pp-view' + on + '" data-i="' + str(i) + '">' + _pdash(key, dash, dash_alt) + _pphone(key, app, app_alt)
                  + '<p class="pp-view-cap"><span>' + t['g_section'] + '</span>' + section + '</p></div>')
        dots += '<i' + (' class="on"' if i == 0 else '') + '></i>'
    eye1, hd1, p1, hint = (t['c_eye'], t['c_h'], t['c_p'], t['c_hint']) if nutri else (t['g_eye'], x['g_h'], t['g_p'], t['g_hint'])
    journey = ('<section class="section pp-journey" id="giro"><div class="wrap">'
               '<div class="hm-head"><div class="section-head"><p class="eyebrow">' + eye1 + '</p><h2>' + hd1 + '</h2></div><p class="lead muted">' + p1 + '</p></div>'
               '<div class="pp-scrolly" data-scrolly><div class="pp-steps">' + steps + '</div>'
               '<div class="pp-stick"><div class="pp-stage"><p class="pp-hint"><span class="dot"></span>' + hint + '</p><div class="pp-views">' + views + '</div><div class="pp-dots" aria-hidden="true">' + dots + '</div></div></div></div>'
               '</div></section>')
    # try
    def tabs(lst, kind):
        lab0 = t['p_app'] if kind == 'app' else t['p_dash']
        out = ''
        for i, (lab, img, ti, de) in enumerate(lst):
            d = _PDIR[key]
            out += ('<button type="button" class="pp-tab' + (' on' if i == 0 else '') + '" aria-pressed="' + ('true' if i == 0 else 'false') + '" data-src="/assets/' + d + '/' + img + '.webp" data-title="' + esc(ti) + '" data-desc="' + esc(de) + '" data-alt="' + esc(lab0 + ': ' + lab) + '">' + lab + '</button>')
        return out
    a0, d0 = t['app_tabs'][0], t['dash_tabs'][0]
    prova = ('<section class="section pp-try" id="provalo"><div class="wrap">'
             '<div class="hm-head"><div class="section-head"><p class="eyebrow">' + t['p_eye'] + '</p><h2>' + t['p_h'] + '</h2></div><p class="lead">' + t['p_p'] + '</p></div>'
             '<div class="pp-try-panel" data-rv>'
             '<div class="pp-try-main" data-tabs><div class="pp-cap"><p class="k">' + t['p_dash'] + '</p><p class="h" data-title>' + d0[2] + '</p><p class="d" data-desc>' + d0[3] + '</p></div>'
             '<div class="pp-tabs">' + tabs(t['dash_tabs'], 'dash') + '</div><div class="pp-try-shot">' + _pdash(key, d0[1], t['p_dash'] + ': ' + d0[0], '', 'loading="lazy" decoding="async"', ' data-img') + '</div></div>'
             '<div class="pp-try-side" data-tabs><div class="pp-cap"><p class="k">' + t['p_app'] + '</p><p class="h" data-title>' + a0[2] + '</p><p class="d" data-desc>' + a0[3] + '</p></div>'
             + _pphone(key, a0[1], t['p_app'] + ': ' + a0[0], '', 'loading="lazy" decoding="async"', ' data-img') + '<div class="pp-tabs sm">' + tabs(t['app_tabs'], 'app') + '</div></div>'
             '</div></div></section>')
    # modules
    def col(i, title, sub, items, dark, cls):
        rows = ''.join('<div class="pp-mrow"><span class="ck">' + _ST_CHECK + '</span><div><b>' + h + '</b><span>' + d + '</span></div></div>' for _, h, d in items)
        return ('<div class="pp-mcol ' + cls + (' dark' if dark else '') + '" data-rv><div class="pp-mcol-top"><p>0' + str(i) + ' · ' + sub + '</p><p class="c">' + str(len(items)) + ' ' + s['mod_n'] + '</p></div><h3>' + title + '</h3><div class="pp-mrows">' + rows + '</div></div>')
    if nutri:
        c = t['cols']
        team = '<div class="pp-team"><p class="k">' + t['team_k'] + '</p><div><p class="h">' + t['team_h'] + '</p><p>' + t['team_p'] + '</p></div></div>'
        mods = col(1, c[0][0], c[0][1], c[0][3], True, 'w5') + col(2, c[1][0], c[1][1], c[1][3], False, 'w4') + '<div class="pp-mstack">' + col(3, c[2][0], c[2][1], c[2][3], False, '') + team + '</div>'
    else:
        mods = col(1, t['m_app'], x['m_sub'][0], t['mod_app'], True, 'w6') + col(2, t['m_dash'], x['m_sub'][1], t['mod_dash'], False, 'w6')
    moduli = ('<section class="section tinta"><div class="wrap"><div class="hm-head"><div class="section-head"><p class="eyebrow">' + t['m_eye'] + '</p><h2>' + t['m_h'] + '</h2></div><p class="lead muted">' + t['m_p'] + '</p></div>'
              '<div class="pp-mods">' + mods + '</div></div></section>')
    demo = _pp_band(lang, t['d_eye'], x['d_h'], t['d_p'], t['d_b'])
    body = '<div class="pp ' + key + '">' + hero + journey + prova + moduli + try_teaser(lang, key) + demo + '</div>'
    return shell(lang, key, t, body, '<script src="/js/product.js" defer></script><script src="/js/projects.js" defer></script>')

def p_fitness(lang, t): return p_prod(lang, 'fitness', t)
def p_nutri(lang, t): return p_prod(lang, 'nutri', t)

def p_projects(lang, t):
    s = S[lang]; x = t['x']
    slots=''.join(f'<div class="slot{" wide" if i==4 else ""}"><span class="slot-l">{lab}</span><div class="pezzo {cls}" style="--i:{i}">{txt}</div></div>' for i,(lab,txt,cls) in enumerate(t['slots']))
    sw=''.join(f'<button type="button" class="sw{" on" if i==0 else ""}" data-color="{hx}" aria-label="{lab}" style="background:{hx}"></button>' for i,(hx,lab) in enumerate(t['colors']))
    rows=''.join(f'<div class="vrow"><span class="vt">{h}</span><div><div>{n}</div><div class="vs">{d}</div></div><span class="vst ok">{t["d_conf"]}</span></div>' for h,n,d in t['d_rows'])
    nh,nn,nd=t['d_newrow']
    nm='<span data-name>' + t['cfg_default'] + '</span>'
    ini = t['cfg_default'].split()[-1][0].upper()
    idx = ''
    cases = ''
    for i, (k, sector, name, claim, desc, stats, tags) in enumerate(x['cases']):
        idx += '<a class="' + k + '" href="#caso-' + k + '"><span>0' + str(i+1) + '</span>' + name + '</a>'
        if k == 'nutri':
            art = _pdash(k, 'dash-conferme', x['alts'][0], 'pj-scr') + _pphone(k, 'app-oggi', x['alts'][1], 'pj-ph')
        else:
            art = _pdash(k, 'dash-home', x['alts'][2], 'pj-scr') + _pphone(k, 'app-home', x['alts'][3], 'pj-ph')
        st = ''.join('<div><b>' + a + '</b><span>' + b + '</span></div>' for a, b in stats)
        tg = ''.join('<span>' + y + '</span>' for y in tags)
        cases += ('<article class="pj-case ' + k + (' flip' if i % 2 else '') + '" id="caso-' + k + '" data-rv><div class="pj-case-art"><div class="pj-case-scene">' + art + '</div><p class="hm-case-tag"><i></i>' + sector + '</p></div>'
                  '<div class="pj-case-copy"><div><p class="k">' + x['case_l'] + ' 0' + str(i+1) + '</p><h2>' + name + '</h2><p class="claim">' + claim + '</p><p class="d">' + desc + '</p></div>'
                  '<div class="pj-stats">' + st + '</div><div class="hm-tags">' + tg + '</div>'
                  '<div class="pj-case-b"><a class="btn light" href="' + href(lang,k) + '">' + x['open'] + ' ' + name + ' →</a><a class="btn ghost-light" href="' + href(lang,k) + '#provalo">' + x['try'] + '</a></div></div></article>')
    idx += '<a href="#prossimo"><span>03</span>' + x['idx3'] + '</a>'
    body=(
f'''<div class="pp"><section class="hm-hero pp-hero pj-hero">
<div class="wrap hm-hero-copy"><p class="hm-eye"><span class="dot"></span>{x['hero_eye']}</p><h1>{x['hero_h1']}</h1><p class="hm-lead">{x['hero_lead']}</p>
  <div class="hero-actions"><a class="btn light" href="#studio">{x['b1']}</a><a class="btn ghost-light" href="{href(lang,'contact')}">{x['b2']}</a></div>
  <div class="pj-idx">{idx}</div></div>
<div class="wrap pj-cases">{cases}</div></section>
<section class="section studio pj-live" id="studio"><div class="wrap">
  <div class="hm-head"><div class="section-head"><p class="eyebrow">{x['live_eye']}</p><h2>{t['cfg_h_pre']}<span class="acc">{nm}</span>{t['cfg_h_post']}</h2></div><p class="lead muted">{t['cfg_p']}</p></div>
  <div class="pj-stage" data-rv>
    <form class="cfg-form" onsubmit="return false">
      <p class="pj-k">{x['cfg_k']}</p>
      <label class="full">{t['f_name']}<input type="text" id="studioName" placeholder="{t['f_name_ph']}" autocomplete="organization"></label>
      <label class="full">{t['f_city']}<input type="text" id="studioCity" placeholder="{t['f_city_ph']}" autocomplete="address-level2"></label>
      <div class="swatches full"><span>{t['f_color']}</span><div>{sw}</div></div>
    </form>
  <div class="pair" data-step="0">
    <div class="dash">
      <div class="dash-head"><span class="ini" data-initial>{ini}</span><div><b>{nm}</b><span class="small muted" data-cityline></span></div><span class="small muted right">{t['d_today']}</span></div>
      <div class="dash-body">
        <div class="day">
          <div class="day-head"><b>{t['d_day']}</b><button type="button" class="btn sm acc-bg" data-act="visit">{t['d_new']}</button></div>
          {rows}
          <div class="vrow new" data-show="1 2 3"><span class="vt">{nh}</span><div><div>{nn}</div><div class="vs">{nd} · {nm}</div></div><span class="vst" data-visitstate>{t['d_wait']}</span></div>
          <p class="small muted" data-show="0">{t['d_hint_new']}</p>
        </div>
        <div class="manage">
          <b>{t['d_manage']}</b>
          <div class="mcard" data-show="wa"><b>{t['d_wa_t']}</b><span>{t['d_wa_s']}</span><span class="acc">{t['d_wa_a']}</span></div>
          <div class="mcard" data-show="2 3"><b>{t['d_ok_t']}</b><span>{t['d_ok_s']}</span></div>
          <div class="mcard"><b>{t['d_ts_t']}</b><span>{t['d_ts_s']}</span></div>
        </div>
      </div>
    </div>
    <div class="phone">
      <div class="ph-head"><span class="ini-o" data-initial>{ini}</span><div><b>{nm}</b><span>{t['p_date']}</span></div></div>
      <p class="ph-hi">{t['p_hi']}</p>
      <div class="ask" data-show="1"><span class="eye">{t['p_ask_eye']}</span><span class="q">{t['p_ask']}</span><span class="s">{t['p_ask_sub']} · {nm}</span><button type="button" data-act="confirm">{t['p_yes']}</button><button type="button" class="ghost">{t['p_no']}</button></div>
      <div class="next" data-show="2 3"><div class="date acc-bg"><span>VEN</span><b>20</b></div><div><span class="eye">{t['p_next_eye']}</span><span>{t['p_next']}</span><span class="ok">{t['p_next_state']}</span></div></div>
      <div class="meal"><span class="eye">{t['p_meal_eye']}</span><span>{t['p_meal']}</span><span class="muted">{t['p_meal_sub']}</span></div>
      <button type="button" class="wa-btn acc-line" data-act="wa" data-show="nowa">{t['p_wa_btn']}</button>
      <div class="bubble" data-show="wa">{t['p_wa_msg']} <span>10:27 ✓✓</span></div>
    </div>
  </div>
  <p class="pj-hint" data-hint data-hints="{esc('|'.join(t['hints']))}">{t['hints'][0]}</p>
  </div>
</div></section>
<section class="section tinta pj-chaos"><div class="wrap">
  <div class="hm-head"><div class="section-head"><p class="eyebrow">{x['chaos_eye']}</p><h2>{x['chaos_h']}</h2></div><p class="lead muted">{x['chaos_p']}</p></div>
  <div class="frame" id="chaos">
    <div class="frame-head"><span class="sq"></span><span>{t['frame_title']}</span><span class="muted small">{t['frame_sub']}</span></div>
    <div class="slots">{slots}</div>
  </div>
</div></section>
<section class="pj-next" id="prossimo"><div class="wrap"><div class="hm-next"><span class="plus" aria-hidden="true">+</span>
  <div><p class="k">{x['case_l']} 03</p><h3>{t['case_next'][1]}</h3><p>{t['case_next'][2]}</p></div>
  <div class="hm-next-b"><a class="btn light" href="{href(lang,'contact')}">{x['b2']}</a></div></div></div></section>
{_pp_band(lang, s['band_eye'], t['band_pre'] + nm + ' <span class="acc">' + t['band_post'].strip() + '</span>', t['band_p'], t['band_b'])}</div>''')
    return shell(lang,'projects',t,body,'<script src="/js/projects.js" defer></script>')

BUILDERS = {'home':p_home,'fitness':p_fitness,'nutri':p_nutri,'projects':p_projects,'custom':p_custom,'about':p_about,'contact':p_contact,'privacy':p_privacy}

import sys, re as _re
def relativize(htmltext, depth):
    pre = '../'*depth if depth else './'
    def fix(m):
        attr, path = m.group(1), m.group(2)
        if path == '/': return f'{attr}="{pre}"'
        return f'{attr}="{pre}{path[1:]}"'
    return _re.sub(r'(href|src)="(/[^"]*)"', fix, htmltext)

if __name__ == '__main__':
    OUT = ROOT / sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == '--relative' else ROOT
    REL = OUT != ROOT
    for lang in ('it','en'):
        for key,(it,en) in PAGES.items():
            t = C[lang][key]
            out = BUILDERS[key](lang,t)
            folder = it if lang=='it' else en
            path = OUT / folder / 'index.html'
            path.parent.mkdir(parents=True, exist_ok=True)
            if REL: out = relativize(out, folder.count('/'))
            path.write_text(out, encoding='utf-8')
            print(f'{str(path.relative_to(ROOT)):32s} {path.stat().st_size:6d} B')
    if REL: sys.exit(0)
    # sitemap
    urls = ''.join(f'<url><loc>https://chiarea.com/{p}</loc></url>' for k,(it,en) in PAGES.items() if k not in ('privacy','custom') for p in (it,en))
    (ROOT/'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    (ROOT/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: https://chiarea.com/sitemap.xml\n')
