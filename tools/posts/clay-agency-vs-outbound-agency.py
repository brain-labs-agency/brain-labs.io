# Spec for blog/clay-agency-vs-outbound-agency.html. Build: python3 tools/blogkit.py tools/posts/clay-agency-vs-outbound-agency.py
EXT = ' target="_blank" rel="noopener"'
CAL = 'https://cal.com/vero-grados-bl-agency/bl-meetings'


def a(href, text):
    return f'<a href="{href}"{EXT}>{text}</a>'


WATERFALL = 'https://www.clay.com/guides/waterfall-enrichment'
PARTNERS = 'https://www.clay.com/partners/solutions'
EXPERTS = 'https://www.clay.com/en/experts'
GOOGLE = 'https://support.google.com/a/answer/14229414'

fig1 = figure(1, table(['', 'Clay agency', 'Outbound agency'], [
    ['<b>Main output</b>', 'Clean, enriched account and contact data, signals and automated workflows.', 'Conversations with buyers: replies and booked meetings.'],
    ['<b>Who does the work</b>', 'GTM engineers and RevOps builders.', 'SDRs or outreach specialists, often with their own data and tools.'],
    ['<b>Typical deliverable</b>', 'Clay tables, enrichment waterfalls, lead scoring, CRM sync, signal alerts.', 'Target lists, messaging, sequences across email, phone and LinkedIn, reply handling.'],
    ['<b>Who writes and sends</b>', 'Usually your team, or AI templates inside the workflow.', 'The agency, in your name.'],
    ['<b>What you own after</b>', 'The workflows and data, if they are built in your accounts.', 'Meetings, learning about the market and, if agreed, lists and domains.'],
    ['<b>Best when</b>', 'You have people who sell, but research and data are slow and manual.', 'You lack the people or time to prospect at all.'],
]), 'The core difference: a Clay agency builds the machine that finds and enriches buyers; an outbound agency runs the conversations. Many firms do some of both, so ask which one they are strongest at.')

fig2 = figure(2, steps('How a Clay enrichment waterfall works', [
    ('Provider A', 'Finds most records'),
    ('Provider B', 'Only the misses'),
    ('Provider C', 'Only the misses'),
    ('Verify', 'Check each result'),
    ('Stop', 'First confident hit'),
], accent=('Verify',)),
    f'Providers are queried in a fixed order and each one only sees the records the previous one missed. Clay calls it {a(WATERFALL, "a fallback chain, not a single lookup")}. Verification (amber) is the step that protects your sender reputation.')

fig3 = figure(3, table(['Your situation', 'Usually the better fit'], [
    ['Reps spend hours per day researching accounts and finding emails.', '<b>Clay agency</b>'],
    ['CRM data is out of date, duplicated or missing key fields.', '<b>Clay agency</b>'],
    ['You want alerts when target accounts hire, raise or expand.', '<b>Clay agency</b>'],
    ['Nobody on the team has time to prospect at all.', '<b>Outbound agency</b>'],
    ['You need meetings this quarter and have no sending setup.', '<b>Outbound agency</b>'],
    ['You want research, writing and sending handled, with a person checking quality.', '<b>Outbound agency that runs its own data layer</b>'],
    ['Your ICP and message are still unclear.', '<b>Neither yet.</b> Founder-led sales or strategy help first.'],
]), 'A quick way to decide. If two rows fit, the one about missing people usually matters more than the one about missing data.')

POST = {
    'slug': 'clay-agency-vs-outbound-agency',
    'title': 'Clay agency vs outbound agency: what each one delivers',
    'h1': 'Clay agency vs outbound agency: what each one <em>delivers</em>',
    'description': 'What a Clay agency does, what an outbound agency does, how their deliverables differ, when you need each one, how to combine them and what to ask before you sign.',
    'category': 'Outbound',
    'date': '2026-12-09',
    'date_label': 'December 9, 2026',
    'hero_img': 'cover-clay-agency-vs-outbound-agency',
    'card_img': 'cover-clay-agency-vs-outbound-agency',
    'card_title': 'Clay agency vs outbound agency: what each one delivers',
    'card_text': 'One builds the data machine, the other runs the conversations. How to tell which one your team needs.',
    'takeaways': [
        'A Clay agency builds your data and automation layer: enrichment, signals, scoring and workflows in Clay. An outbound agency runs prospecting and outreach and hands you replies and meetings.',
        'Hire a Clay agency when you have people who sell but research and data slow them down. Hire an outbound agency when you lack the people or time to prospect.',
        'Clay workflows are only as good as what happens next. Enriched data still needs a clear ICP, a good message, safe sending and someone to handle replies.',
        'Before you sign either one, ask who owns the workflows, data and domains, who reviews messages in your name, and what exists after the first month.',
    ],
    'intro': (
        "<p>A Clay agency and an outbound agency solve different problems. A Clay agency builds the system that finds, enriches and scores the right accounts using Clay, a data and workflow platform popular with sales teams. An outbound agency uses data like that to start conversations with buyers and book meetings for you.</p>"
        "<p>The confusion is understandable. Many Clay agencies now offer outreach, many outbound agencies use Clay, and founders on Reddit regularly ask whether a \"Clay agency\" is just a lead gen agency with a new name. This guide explains what each one delivers, when you need which, how they fit together and what to ask before you sign. Each section opens with the direct answer.</p>"
    ),
    'cta': {
        'inline_lead': 'Want the data and the conversations in one place?',
        'inline_text': 'Book a 30 minute call to see the Agent Base: AI agents find and research accounts and draft the outreach, and a dedicated Agent Base manager approves every message before it reaches a buyer.',
        'href': CAL,
        'target': EXT,
        'button': 'Book a call',
        'band_label': 'The Agent Base',
        'band_h2': 'Research, outreach and replies, <em>checked</em> by a person.',
        'band_text': 'Scout finds accounts with a reason to talk, Lens researches them and Quill drafts the message. Your dedicated Agent Base manager approves every word, Relay sends at a safe pace, Echo sorts every reply and Atlas briefs you before each meeting.',
    },
    'sections': [
        ('clay-agency', 'What a Clay agency does', (
            "<p>A Clay agency is a consultancy that builds go-to-market data and automation in Clay for its clients: finding accounts and contacts, enriching them from many data providers, tracking buying signals, scoring leads and pushing the results into a CRM or outreach tool. Its product is a working system, not a list of meetings.</p>"
            "<p>Clay itself runs a formal partner program. It says its Solutions Partners " + a(PARTNERS, '\"deliver top-tier AI-powered GTM work\"') + ", and it groups them into four tiers, from Artisan to Elite Studio, based on experience and the size of clients they serve. Its public directory describes them as " + a(EXPERTS, 'GTM and RevOps consultancies focused on product implementation and systems design') + ", and it listed 201 partners when we checked in December 2026.</p>"
            "<p>The typical work of a Clay agency includes:</p>"
            "<ul><li><b>Account and contact sourcing.</b> Building lists from company databases, job boards, websites and other sources, filtered to your ICP.</li>"
            "<li><b>Enrichment.</b> Filling in emails, phone numbers, company size, tech stack and other fields by querying several data providers in sequence.</li>"
            "<li><b>Signals.</b> Alerts when a target account hires for a role, raises funding, opens an office or changes leadership.</li>"
            "<li><b>Scoring and routing.</b> Deciding which accounts matter most and sending them to the right rep or sequence.</li>"
            "<li><b>AI research steps.</b> Using AI inside Clay to read websites and summarize what a company does, so a rep or template can reference it.</li>"
            "<li><b>Integrations.</b> Keeping Clay, the CRM and outreach tools in sync.</li></ul>"
            "<p>Partner descriptions in Clay's directory show the range: one offers " + a(EXPERTS, '\"GTM engineering-as-a-service\"') + ", another promises " + a(EXPERTS, '\"signal-based GTM systems that turn data chaos into pipeline momentum\"') + ". The common thread is systems. Some Clay agencies also write and send outreach, but the core skill is engineering the data layer.</p>"
        )),
        ('outbound-agency', 'What an outbound agency does', (
            "<p>An outbound agency runs prospecting and outreach for you and delivers conversations: replies from buyers and meetings in your calendar. Its product is pipeline activity, and its core skills are targeting, messaging, sending safely and handling replies.</p>"
            "<p>A full outbound agency, sometimes called SDR as a service, usually handles:</p>"
            "<ul><li><b>ICP and targeting.</b> Agreeing with you on which companies and roles to go after.</li>"
            "<li><b>Data.</b> Building and cleaning the lists, often with Clay or similar tools behind the scenes.</li>"
            "<li><b>Messaging.</b> Writing first messages and follow ups, and testing what buyers respond to.</li>"
            "<li><b>Sending infrastructure.</b> Domains, mailboxes and warm up, set up to meet rules such as " + a(GOOGLE, "Google's sender guidelines") + ", so your emails reach inboxes.</li>"
            "<li><b>Multichannel outreach.</b> Email, phone and LinkedIn, depending on where each buyer can be reached.</li>"
            "<li><b>Reply handling and booking.</b> Answering interested replies, handling objections and booking meetings that meet the definition you agreed on.</li>"
            "<li><b>Reporting.</b> What was sent, who replied, what was booked and what the agency learned about your market.</li></ul>"
            "<p>The key difference from a Clay agency is who talks to buyers. An outbound agency writes and sends in your name, which makes quality control far more important. A mistake in a Clay table costs a bad record. A mistake in an email costs a buyer's first impression of your company.</p>"
            "<p>The quality of outbound agencies varies widely. Some send high volume with thin research and count emails sent. Others send less, research each account and count qualified meetings. The questions at the end of this guide help you tell them apart.</p>"
        )),
        ('side-by-side', 'Clay agency vs outbound agency, side by side', (
            "<p>The short version: a Clay agency hands you better data and workflows, and an outbound agency hands you conversations. One improves the machine your team uses; the other runs the machine for you.</p>"
            + fig1 +
            "<p>Three differences matter most when you compare proposals:</p>"
            "<ul><li><b>The unit of success.</b> A Clay agency is judged on data coverage, accuracy and time saved for your team. An outbound agency is judged on replies and qualified meetings. Mixing the two creates disputes: a Clay agency should not be blamed for a weak message, and an outbound agency should not be praised for a big list.</li>"
            "<li><b>Who needs to be on your side.</b> A Clay build is only useful if someone on your team, a rep, an SDR or a founder, uses the output every day. An outbound agency needs much less of your time after launch, but it needs a clear ICP and fast feedback on meetings.</li>"
            "<li><b>Where risk sits.</b> With a Clay agency, the main risk is a complex system nobody maintains after the build. With an outbound agency, the main risk is your brand and your sending domains.</li></ul>"
            "<p>Neither is better in general. The right choice depends on what your team is missing today, which the next section covers.</p>"
        )),
        ('waterfall', 'Why Clay agencies talk about waterfalls and signals', (
            "<p>Clay agencies talk about waterfalls because no single data provider finds everyone, and chaining several of them fills more gaps. They talk about signals because a reason to reach out now matters more than a bigger list.</p>"
            "<p>Clay's own guide puts it simply: " + a(WATERFALL, '\"No single provider wins on both quality and coverage.\"') + " In a waterfall, providers are lined up in a fixed order, and the second one " + a(WATERFALL, '\"only sees the records the first one missed\"') + ". Clay says its work email waterfall " + a(WATERFALL, 'cascades across more than 100 email providers in sequence') + ".</p>"
            + fig2 +
            "<p>This is real value, and it is why many outbound teams use enrichment waterfalls. But a few cautions apply:</p>"
            "<ul><li><b>More coverage is not more meetings.</b> Finding an email for 80% of a list instead of 40% only helps if those people are worth contacting and the message is worth reading.</li>"
            "<li><b>Coverage claims are vendor claims.</b> Clay's guide reports " + a(WATERFALL, 'customer results such as roughly doubled enrichment coverage') + ". Ask any agency for results on data like yours, measured by bounce rate after sending, not by fields filled.</li>"
            "<li><b>Verification protects your domain.</b> Unverified emails bounce, and bounces hurt your sender reputation. The verify step in figure 2 is not optional.</li></ul>"
            "<p>Signals work the same way. A hiring post, a new office or a leadership change gives you a reason to write that a static list never does. The best signal setups are narrow: a few triggers that truly predict buying in your market, not dozens of alerts nobody reads.</p>"
        )),
        ('which-one', 'Which one does your team need?', (
            "<p>Choose a Clay agency if you have people who sell but research and data slow them down. Choose an outbound agency if you lack the people or time to prospect at all. If your ICP and message are still unclear, you need neither yet.</p>"
            + fig3 +
            "<p>A few situations deserve more detail:</p>"
            "<ul><li><b>You have two or three SDRs.</b> A Clay build can give each rep hours back every week and better reasons to reach out. Make sure someone owns the system after the agency leaves.</li>"
            "<li><b>You are a founder doing sales alone.</b> A Clay build mostly gives you more accounts you do not have time to contact. An outbound agency, or a first sales hire, is usually the better first step.</li>"
            "<li><b>You tried an AI SDR that sent a lot and booked little.</b> The problem was rarely data alone. You probably need better targeting, better writing and a person checking what goes out, which is outbound work.</li>"
            "<li><b>You sell into a small or niche market.</b> Every account matters, so research depth beats coverage. Either option can work, as long as the partner treats each account individually.</li></ul>"
            "<p>And if nobody can describe your best customer in one sentence, start with founder-led sales or strategy work. Both kinds of agency scale what you know; neither discovers it for you.</p>"
        )),
        ('questions', 'Questions to ask before you sign either one', (
            "<p>Ask what you will own, who does the work, how success is measured and what happens after the first month. The answers separate partners who build something lasting from vendors who rent you activity.</p>"
            "<p><b>For a Clay agency:</b></p>"
            "<ul><li><b>Will everything be built in our Clay and CRM accounts?</b> If the workflows live in the agency's workspace, you lose them when the contract ends.</li>"
            "<li><b>Who maintains it after launch?</b> Providers change, fields break and signals drift. Ask for documentation and training for your team.</li>"
            "<li><b>How will you measure data quality?</b> Ask for bounce rates after real sends and accuracy checks on a sample, not only coverage percentages.</li>"
            "<li><b>Which Clay partner tier are you, and can we see similar builds?</b> Clay's " + a(PARTNERS, 'partner program') + " asks partners to show their work. You can ask the same.</li></ul>"
            "<p><b>For an outbound agency:</b></p>"
            "<ul><li><b>Who reads each message before it is sent?</b> A person, or an automated sequence? This decides how your brand sounds to buyers.</li>"
            "<li><b>What counts as a qualified meeting?</b> Agree on it in writing before launch.</li>"
            "<li><b>Whose domains and mailboxes do you send from?</b> Know who owns them and what happens to them if you part ways.</li>"
            "<li><b>What will exist at the end of month one?</b> A live campaign, early replies and a written view of what buyers are saying.</li></ul>"
            "<p>For both, ask to speak with a client who sells to buyers like yours.</p>"
        )),
        ('agent-base', 'Where the Agent Base fits', (
            "<p>The Agent Base is an outbound service with its own data layer built in. AI agents do the work a Clay agency would build, finding and researching accounts, and they also draft the outreach. A dedicated Agent Base manager approves every message before a buyer sees it and handles the conversations that follow.</p>"
            "<ul><li><b>Scout</b> finds companies in your market that show a reason to buy right now, and the person who decides. This is the signal and sourcing work.</li>"
            "<li><b>Lens</b> researches each account so every message carries something specific. This is the enrichment and research work.</li>"
            "<li><b>Quill</b> writes the first message and the follow ups.</li>"
            "<li><b>Your dedicated Agent Base manager</b> reads and approves every message. Nothing reaches a buyer without this step.</li>"
            "<li><b>Relay</b> sends approved messages at a safe pace, <b>Echo</b> sorts every reply and passes interested buyers to the manager, and <b>Atlas</b> writes a short brief before each booked meeting.</li></ul>"
            "<p>If you already have SDRs and only need better data and workflows, a Clay agency is probably the better fit, and we will say so on the first call. If you want research, outreach and replies handled end to end, with a person accountable for every message, that is what the Agent Base is for.</p>"
        )),
    ],
    'conclusion': (
        "<p>The labels overlap, but the jobs are different. A Clay agency builds the data machine; an outbound agency runs the conversations. Pick based on what your team is missing today. To recap:</p>"
        "<ol><li><b>A Clay agency</b> delivers enrichment, signals, scoring and workflows in Clay. Its success is better data and time saved.</li>"
        "<li><b>An outbound agency</b> delivers replies and meetings by targeting, writing, sending and handling replies in your name.</li>"
        "<li><b>Waterfalls and signals</b> are real advantages, but coverage only matters if the message and sending are good.</li>"
        "<li><b>Have sellers but slow research?</b> Consider a Clay agency. <b>No one to prospect?</b> Consider an outbound agency.</li>"
        "<li><b>Unclear ICP?</b> Neither yet. Learn through founder-led sales first.</li>"
        "<li><b>Before you sign,</b> settle ownership of workflows, data and domains, who reviews messages and what exists after month one.</li></ol>"
        "<p>If you want research and outreach run for you, with a person approving every message, " + a(CAL, 'book a call about the Agent Base') + ".</p>"
    ),
    'faq': [
        ('What is a Clay agency?',
         'A Clay agency is a consultancy that builds go-to-market data and automation in Clay: sourcing accounts and contacts, enriching them from several data providers, tracking buying signals, scoring leads and syncing results to a CRM or outreach tool. Clay lists its certified partners in a public directory.'),
        ('What is the difference between a Clay agency and a lead generation agency?',
         'A Clay agency mainly builds the data and workflow system your team uses. A lead generation or outbound agency uses data to contact buyers for you and hands you replies and meetings. Some firms do both, so ask which part they are strongest at.'),
        ('Do outbound agencies use Clay?',
         'Many do, alongside other data tools, to build and enrich target lists. Using Clay does not make an agency good at outbound, though. Targeting, writing, safe sending and reply handling decide the results.'),
        ('What is waterfall enrichment?',
         'Waterfall enrichment queries several data providers in a fixed order, and each provider only looks up the records the previous ones missed. It finds more emails and phone numbers than any single provider, but results should still be verified before sending.'),
        ('Do I need a Clay agency if I have no SDRs?',
         'Usually not as a first step. A Clay build gives you better data, but someone still has to write, send and follow up. Without sellers, an outbound agency or a first sales hire usually creates conversations faster.'),
        ('Can a Clay agency book meetings for me?',
         'Some offer outreach and meeting booking as an extra service. Ask who writes and reviews the messages, whose domains they send from and how they define a qualified meeting, exactly as you would with an outbound agency.'),
        ('Is the Agent Base a Clay agency?',
         'No. The Agent Base is an outbound service with its own research layer: AI agents find and research accounts and draft the outreach, and a dedicated Agent Base manager approves every message and handles replies. It delivers conversations, not a system for your team to run.'),
    ],
}
