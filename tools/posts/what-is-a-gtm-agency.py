# Spec for blog/what-is-a-gtm-agency.html. Build: python3 tools/blogkit.py tools/posts/what-is-a-gtm-agency.py
EXT = ' target="_blank" rel="noopener"'
CAL = 'https://cal.com/vero-grados-bl-agency/bl-meetings'


def a(href, text):
    return f'<a href="{href}"{EXT}>{text}</a>'


MARKETERHIRE = 'https://marketerhire.com/blog/go-to-market-agency'
POYAR = 'https://kylepoyar.substack.com/p/do-you-need-a-gtm-engineer'
APOLLO = 'https://www.apollo.io/magazine/the-gtm-engineer-boom-inside-the-fastest-growing-job-in-b2b-sales'
CLAY = 'https://community.clay.com/x/content-and-events/msg_iI3K8n3m1QVY/comprehensive-gtm-engineer-market-analysis-2930-jo'
GARTNER_REPFREE = 'https://www.gartner.com/en/newsroom/press-releases/2026-03-09-gartner-sales-survey-finds-67-percent-of-b2b-buyers-prefer-a-rep-free-experience'
GARTNER_VALIDATE = 'https://www.gartner.com/en/newsroom/press-releases/2026-05-20-gartner-survey-finds-sixty-nine-percent-of-b-two-b-buyers-turn-to-sales-reps-to-validate-ai-generated-insights'
GOOGLE = 'https://support.google.com/a/answer/14229414'

fig1 = figure(1, table(['Type of partner', 'What it mainly delivers', 'Best when'], [
    ['<b>Full GTM agency</b>', 'Market and ICP research, positioning, messaging, channel plan, sales enablement and launch measurement.', 'You are launching a product or entering a new market and the strategy itself is the open question.'],
    ['<b>Marketing or demand gen agency</b>', 'Ads, content, SEO, events and inbound lead flow.', 'Your message works and you need more people to hear it.'],
    ['<b>GTM engineering or Clay agency</b>', 'Data enrichment, signal tracking, lead scoring and automated workflows between your tools.', 'You know who to sell to, but your data and systems are manual and messy.'],
    ['<b>Outbound or SDR agency</b>', 'Prospecting, outreach by email, phone and LinkedIn, and booked meetings.', 'Your ICP and offer are clear and you need conversations with buyers now.'],
    ['<b>Fractional GTM leader</b>', 'A part-time senior person who sets the plan and manages your team or vendors.', 'You need judgment and ownership more than hands.'],
]), 'Five kinds of partner that use the "GTM" label. Most confusion comes from buying one type while expecting the output of another.')

fig2 = figure(2, bar_chart('Job posts per GTM engineer post, June to August 2025', [
    ('SDR', 92),
    ('SalesOps', 35),
    ('RevOps', 14),
    ('RevTech or MarTech', 5),
], highlight=('RevOps',)),
    f'For every GTM engineer job post between June and August 2025 there were 92 SDR posts, 35 SalesOps posts, 14 RevOps posts and 5 RevTech or MarTech posts. The role is growing fast from a small base. Source: {a(POYAR, "Kyle Poyar, Growth Unhinged, September 2025")}, using job data from Sumble.')

fig3 = figure(3, steps('What a good GTM engagement looks like', [
    ('Diagnose', 'Data and deals'),
    ('Decide', 'ICP and offer'),
    ('Message', 'Test with buyers'),
    ('Build', 'Data and tools'),
    ('Run', 'Weekly loop'),
    ('Hand over', 'Your team owns it'),
], accent=('Hand over',)),
    'Six stages of a GTM engagement that leaves you stronger. The last stage (amber) is the one to agree on before you sign: what your team will own, and how, when the agency steps back.')

POST = {
    'slug': 'what-is-a-gtm-agency',
    'title': 'What is a GTM agency, and do you need one?',
    'h1': 'What is a GTM agency, and do you <em>need</em> one?',
    'description': 'What a GTM (go-to-market) agency is, what it delivers, how it differs from marketing, outbound and GTM engineering agencies, when you need one, when you do not, and what to ask before you sign.',
    'category': 'Outbound',
    'date': '2026-12-08',
    'date_label': 'December 8, 2026',
    'hero_img': 'cover-what-is-a-gtm-agency',
    'card_img': 'cover-what-is-a-gtm-agency',
    'card_title': 'What is a GTM agency, and do you need one?',
    'card_text': 'What the label covers, the five kinds of GTM partner, and how to tell which one your company actually needs.',
    'takeaways': [
        'A GTM (go-to-market) agency helps a company decide who to sell to, what to say and through which channels, and then helps execute that plan. The label now covers several different kinds of firm.',
        'In 2026 "GTM agency" can mean a launch strategy firm, a demand gen shop, a GTM engineering or Clay agency, or an outbound team. Ask which one you are talking to before you compare proposals.',
        'You need strategy help when your ICP, offer or message is still unclear. You need execution help when those are clear and you simply lack the hands or the systems.',
        'The best engagements end with something your team owns: a written ICP, tested messages, clean data and a weekly routine. Agree on that handover before you sign.',
    ],
    'intro': (
        "<p>A GTM agency is an outside team that helps a company take a product to market: choosing the right buyers, shaping the message, picking the channels and running the work that turns all of that into pipeline. The term is everywhere in 2026, on LinkedIn profiles, agency websites and Reddit threads where founders ask what it actually means.</p>"
        "<p>The confusion is fair. The same label is used by strategy consultancies, marketing agencies, GTM engineering shops built around tools like Clay, and outbound teams that book meetings. This guide explains what a GTM agency is, the five kinds you will meet, when you need one and when you do not, and how to check a partner before you sign. Each section opens with the direct answer.</p>"
    ),
    'cta': {
        'inline_lead': 'Your ICP is clear and you need conversations now?',
        'inline_text': 'Book a 30 minute call to see the Agent Base: AI agents find and research accounts and draft the emails, and a dedicated Agent Base manager approves every message before it reaches a buyer.',
        'href': CAL,
        'target': EXT,
        'button': 'Book a call',
        'band_label': 'The Agent Base',
        'band_h2': 'Go-to-market <em>execution</em>, checked by a person.',
        'band_text': 'Scout finds accounts with a reason to talk, Lens researches them and Quill drafts the email. Your dedicated Agent Base manager approves every message, Relay sends it at a safe pace, Echo sorts every reply and Atlas briefs you before each meeting.',
    },
    'sections': [
        ('what-it-is', 'What a GTM agency is', (
            "<p>A GTM agency is a firm that plans and often runs the go-to-market work for a product or company: research into the market and the ideal customer profile, positioning, messaging, channel choice, sales enablement and measurement. The difference from a classic marketing agency is scope; a GTM agency is supposed to connect strategy, marketing and sales instead of owning one channel.</p>"
            "<p>MarketerHire, a talent marketplace, describes a go-to-market agency as one that helps businesses " + a(MARKETERHIRE, 'plan, execute, and optimize the launch of new products or services') + ", and says that instead of handling only ads or content it builds and executes the GTM strategy, from research and positioning to sales enablement and post-launch measurement. Most definitions agree on that core list:</p>"
            "<ul><li><b>Market and ICP research.</b> Which segments have the problem, which ones can buy, and who inside those companies decides.</li>"
            "<li><b>Positioning and messaging.</b> Why your product, why now and why not the alternative, written in the buyer's words.</li>"
            "<li><b>Channel plan.</b> Which mix of outbound, inbound, partners, events and product-led motions fits the buyer and the deal size.</li>"
            "<li><b>Sales enablement.</b> Talk tracks, objection handling, case material and the handoff between marketing and sales.</li>"
            "<li><b>Measurement.</b> The few numbers that show whether the plan works.</li></ul>"
            "<p>One note on the acronym: in analytics, GTM also means Google Tag Manager, an unrelated tracking service. Here, GTM always means go-to-market.</p>"
            "<p>More important, \"GTM agency\" describes a promise, not a fixed service. One firm with the label delivers a launch plan, another a running outbound program. Find out which kind each one is before you compare proposals.</p>"
        )),
        ('five-kinds', 'The five kinds of GTM partner you will meet', (
            "<p>In practice, most firms that call themselves GTM agencies fall into one of five groups: full GTM strategy agencies, marketing or demand gen agencies, GTM engineering or Clay agencies, outbound or SDR agencies, and fractional GTM leaders. Each one is good at something different, and each one is the wrong choice for a problem it was not built to solve.</p>"
            + fig1 +
            "<p><b>Full GTM agencies</b> are strongest at a launch, a new segment or a new country. Their output is a decision about who to target and what to say.</p>"
            "<p><b>Marketing and demand gen agencies</b> amplify a message that already works; they rarely fix an unclear ICP.</p>"
            "<p><b>GTM engineering agencies</b> are the newest group. They build the data and automation layer behind outbound: enrichment, signal tracking, scoring and routing between your CRM and your outreach tools. Kyle Poyar's Growth Unhinged cited an estimate that " + a(POYAR, 'around 45% of people with a GTM engineer title are actually agencies or consultants') + ", and noted that Clay's partner directory alone listed more than 120 agencies.</p>"
            "<p><b>Outbound and SDR agencies</b> do the prospecting and outreach and hand you meetings. Their output is the most concrete of the five: conversations with buyers in your calendar.</p>"
            "<p><b>Fractional GTM leaders</b> are individuals who bring senior judgment part time and often manage the other vendors.</p>"
            "<p>Many firms mix two or three of these. Ask which part they are strongest at.</p>"
        )),
        ('why-now', 'Why everyone is a GTM agency in 2026', (
            "<p>The label spread because the work changed. Buyers now research alone and with AI, outbound depends on data and signals more than volume, and a new technical role, the GTM engineer, appeared to build the systems behind it. Agencies renamed themselves to match.</p>"
            "<p>Buyer behavior is the first driver. Gartner found that " + a(GARTNER_REPFREE, '67% of B2B buyers prefer a rep-free experience') + ", yet in a separate survey " + a(GARTNER_VALIDATE, '69% said they turn to sales reps to validate AI-generated insights') + ". Companies need marketing, data and sales to work as one motion, and firms that touch more than one part of it adopted the go-to-market name.</p>"
            "<p>The second driver is the GTM engineer. Apollo describes the role as someone hired to " + a(APOLLO, 'design and build systems that move a prospect from a random lead to a qualified conversation') + ", and notes that postings took off around 2023. Growth since then has been steep but from a small base:</p>"
            + fig2 +
            "<ul><li>Kyle Poyar counted " + a(POYAR, '45 GTM engineer job posts in one month of 2025') + ", up from fewer than 10 a month in 2024.</li>"
            "<li>A Clay community member who tracked postings across LinkedIn, Slack and Upwork reported " + a(CLAY, 'growth from 290 to 2,930 GTM engineer jobs between June and November 2025') + ", with Clay named in 62% of them. It is a community analysis, not an official report, but the direction matches the other sources.</li>"
            "<li>Apollo cited a Bloomberry analysis finding that " + a(APOLLO, 'nine of the ten most common responsibilities in GTM engineering roles also appear in RevOps postings') + ". Much of the new title is RevOps work with more automation.</li></ul>"
            "<p>The third driver is AI. Apollo's own 2026 survey found that " + a(APOLLO, 'AI adoption on revenue teams reached 97%, but only 17% described their setup as fully operational') + ". That gap between buying tools and getting results is exactly where many GTM agencies now sell their services.</p>"
        )),
        ('need-one', 'Signs you need a GTM agency, and signs you do not', (
            "<p>You likely need a GTM agency when the strategy itself is the open question: you cannot say in one sentence who your best customer is, deals come from very different kinds of companies, or you are entering a market you do not know. You likely do not need one when your ICP and message are clear and the real gap is capacity or systems.</p>"
            "<p><b>Signs that strategy help is worth it:</b></p>"
            "<ul><li>Your best customers look nothing like each other, and nobody agrees on which ones to chase.</li>"
            "<li>You are launching a new product, moving upmarket or entering a new country.</li>"
            "<li>Marketing and sales describe the product in different words, and buyers notice.</li>"
            "<li>Founder-led sales works, but nobody else can repeat it because the reasons it works were never written down.</li></ul>"
            "<p><b>Signs you need execution, not strategy:</b></p>"
            "<ul><li>You can name your ICP, the titles you sell to and the problems you solve, and recent wins confirm it.</li>"
            "<li>The message works in conversations; you just do not have enough of them.</li>"
            "<li>Your data is messy and research takes your team hours per account.</li>"
            "<li>You tried an AI tool that sent a lot and booked little, and you want the same reach with human judgment.</li></ul>"
            "<p>In the second case, a full GTM agency may sell you strategy you already have; an outbound team or GTM engineering partner is usually faster. If you mostly need an owner, consider a fractional leader or a strong hire.</p>"
            "<p>And a company with a handful of customers and no repeatable pattern usually learns faster through founder-led sales than through any agency. Outside help scales what you know; it rarely discovers it for you.</p>"
        )),
        ('good-engagement', 'What a good GTM engagement looks like', (
            "<p>A good GTM engagement moves from diagnosis to decisions to a running motion, and ends with your team owning the result. It should produce written decisions and working systems, not only a presentation.</p>"
            + fig3 +
            "<ol><li><b>Diagnose.</b> The agency studies your won and lost deals, your CRM data and a few customer conversations. Opinions about the market come after the evidence from your own pipeline.</li>"
            "<li><b>Decide.</b> A written ICP, the buying roles to target, the problems that trigger a purchase and the offer to lead with. If this fits on one page, everyone can use it.</li>"
            "<li><b>Message.</b> Short messages tested with real buyers, by email, phone or in calls, and kept or dropped based on what buyers say, not on internal taste.</li>"
            "<li><b>Build.</b> The data, signals and tools that make the plan repeatable: account lists, enrichment, sending infrastructure that follows " + a(GOOGLE, "Google's sender guidelines") + ", and a CRM that records what happens.</li>"
            "<li><b>Run.</b> A weekly loop: review replies and meetings, adjust targets and messages, repeat.</li>"
            "<li><b>Hand over.</b> Documentation, recorded decisions and clear owners on your side, so the motion keeps working when the agency steps back or changes scope.</li></ol>"
            "<p>Two failure patterns are common. The first stops at stage two: a polished deck, then nothing that touches a buyer. MarketerHire puts it bluntly, warning that the wrong partner can leave you " + a(MARKETERHIRE, 'overpaying for slide decks that never turn into revenue') + ". The second skips straight to tools and volume without checking the ICP and message. Both skip the step that would have shown they were wrong.</p>"
        )),
        ('questions', 'Questions to ask a GTM agency before you sign', (
            "<p>Ask what the agency will deliver, who will do the work, how results will be measured and what you will own at the end. Clear answers to those four questions separate a partner from a vendor that resells activity.</p>"
            "<ul><li><b>Which of the five kinds are you, really?</b> Ask what share of their work is strategy, marketing, GTM engineering or outbound, and what they subcontract.</li>"
            "<li><b>What will exist at the end of month one?</b> A written ICP? Tested messages? A live campaign? Vague answers here predict vague results later.</li>"
            "<li><b>Who works on my account every week?</b> Names and roles, not a team page. Ask how many other clients each person handles.</li>"
            "<li><b>How do you measure success?</b> Prefer qualified meetings, pipeline and learning about the market over emails sent, accounts enriched or slides produced. Agree on what a qualified meeting means before launch.</li>"
            "<li><b>Who reviews what goes out in our name?</b> If outreach is part of the scope, ask whether a person reads every message before it is sent, or whether tools send on their own.</li>"
            "<li><b>What do we own?</b> Data, lists, domains, sequences, documentation and tool accounts should be in your name, so you keep them if the relationship ends.</li>"
            "<li><b>Can we talk to a client with a similar motion?</b> Same deal size, same kind of buyer.</li>"
            "<li><b>How do we end it?</b> Notice period, handover steps and what happens to work in progress.</li></ul>"
            "<p>Also ask what they would <i>not</i> do for you; a good partner will say when you need a hire or a different firm instead. Kyle Poyar's advice on GTM engineering partners applies to every kind: " + a(POYAR, "don't skip the agency vetting process") + ".</p>"
        )),
        ('agent-base', 'Where the Agent Base fits', (
            "<p>The Agent Base is not a full GTM agency. It is outbound execution for US B2B companies that already know who they sell to: a base of AI agents that do the research and drafting, and a dedicated Agent Base manager who approves every email before it reaches a buyer.</p>"
            "<p>In the language of this guide, it sits between the outbound agency and the GTM engineering agency. The agents handle the data and automation work, and a person handles judgment:</p>"
            "<ul><li><b>Scout</b> finds companies in your market that show a reason to buy right now, and the person who decides.</li>"
            "<li><b>Lens</b> researches each account so the first email carries something specific, not a template.</li>"
            "<li><b>Quill</b> writes the first email and the follow ups.</li>"
            "<li><b>Your dedicated Agent Base manager</b> reads and approves every message. Nothing reaches a buyer without this step.</li>"
            "<li><b>Relay</b> sends approved emails at a safe pace, <b>Echo</b> sorts every reply and passes interested ones to the manager, and <b>Atlas</b> writes a short brief before each booked meeting.</li></ul>"
            "<p>What it does not replace is the strategy work described earlier. If your ICP is still a guess, we will say so on the first call, and the first weeks of outbound will be about learning which segment responds rather than booking at scale. If you need a full positioning project, a launch plan or paid marketing, a GTM strategy agency or a marketing partner is the better fit, and the Agent Base can run outbound once those decisions are made.</p>"
        )),
    ],
    'conclusion': (
        "<p>\"GTM agency\" is a useful label for a real need: connecting who you sell to, what you say and how you reach them. But it covers very different firms, so the first job is to name your problem before you choose a partner. To recap:</p>"
        "<ol><li><b>A GTM agency</b> helps decide and run the go-to-market plan: ICP, positioning, messaging, channels, enablement and measurement.</li>"
        "<li><b>Five kinds of firm</b> use the label: strategy agencies, demand gen agencies, GTM engineering or Clay agencies, outbound teams and fractional leaders.</li>"
        "<li><b>The label spread</b> because buyers changed, the GTM engineer role took off and AI tools created a gap between adoption and results.</li>"
        "<li><b>Buy strategy</b> when your ICP and message are unclear; buy execution when they are clear and you lack hands or systems.</li>"
        "<li><b>A good engagement</b> runs from diagnosis to a weekly loop and ends with your team owning the work.</li>"
        "<li><b>Before you sign</b>, ask what exists after month one, who does the work, how success is measured and what you own.</li></ol>"
        "<p>If your ICP is clear and you need more qualified conversations with US B2B buyers, " + a(CAL, 'book a call about the Agent Base') + " and see how AI agents and a dedicated Agent Base manager run outbound together.</p>"
    ),
    'faq': [
        ('What does GTM agency mean?',
         'GTM agency means go-to-market agency: a firm that helps a company decide who to sell to, what to say and which channels to use, and then helps run that plan. In web analytics, GTM can also mean Google Tag Manager, which is an unrelated tracking service.'),
        ('What does a GTM agency do?',
         'A full GTM agency typically handles market and ICP research, positioning and messaging, a channel plan, sales enablement and measurement. Many firms that use the label focus on one part of that, such as demand generation, GTM engineering or outbound prospecting.'),
        ('What is the difference between a GTM agency and a marketing agency?',
         'A marketing agency usually owns channels such as ads, content or SEO. A GTM agency is supposed to connect strategy, marketing and sales, starting with who to target and what to say. In practice the line is blurry, so ask each firm what it actually delivers.'),
        ('What is a GTM engineering or Clay agency?',
         'It is a firm that builds the data and automation behind outbound: enrichment, signal tracking, lead scoring and workflows between your CRM and outreach tools, often built in Clay. It makes outbound more precise but does not, by itself, decide your strategy or write and review your messages.'),
        ('Do startups need a GTM agency?',
         'Usually not at the very start. Early companies learn fastest through founder-led sales. A GTM agency becomes useful when you have some customers but no repeatable pattern, are launching into a new segment, or have a clear plan and lack the capacity to run it.'),
        ('How do I choose a GTM agency?',
         'Name your problem first: strategy, amplification, systems or conversations. Then ask each firm what will exist after month one, who works on your account, how success is measured, who reviews outreach and what you own at the end. Ask to speak with a client that sells to buyers like yours.'),
        ('Is the Agent Base a GTM agency?',
         'Not a full one. The Agent Base is outbound execution for US B2B companies with a clear ICP: AI agents research accounts and draft emails, and a dedicated Agent Base manager approves every message before it is sent. It works alongside, not instead of, strategy work when that is still needed.'),
    ],
}
