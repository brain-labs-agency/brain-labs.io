# Spec for blog/pipeline-generation-strategy-small-sales-teams.html. Build: python3 tools/blogkit.py tools/posts/pipeline-generation-strategy-small-sales-teams.py
EXT = ' target="_blank" rel="noopener"'
CAL = 'https://cal.com/vero-grados-bl-agency/bl-meetings'


def a(href, text):
    return f'<a href="{href}"{EXT}>{text}</a>'


KELLBLOG = 'https://www.kellblog.com/the-four-sources-of-pipeline-and-the-balance-across-them/'
A16Z = 'https://a16z.com/pipeline-cures-all/'
SALESLOFT = 'https://www.salesloft.com/resources/guides/state-of-pipeline-generation'
HUBSPOT = 'https://blog.hubspot.com/sales/how-small-business-salespeople-generate-their-best-leads'
GARTNER18 = 'https://www.gartner.com/en/newsroom/press-releases/2018-08-08-gartner-says-b2b-buyers-want-more-simplicity-in-accessing-the-right-information-with-or-without-a-sales-rep'
SF26 = 'https://www.salesforce.com/en-us/wp-content/uploads/sites/4/documents/reports/sales/salesforce-state-of-sales-report-2026.pdf'
COGNISM = 'https://www.cognism.com/cold-calling-report-2025'

fig1 = figure(1, bar_chart('What sellers say about pipeline generation', [
    ('Pipeline quota is higher than last year', 86.1),
    ('Focused on personalization and relevance', 76.2),
    ('Top barrier: buyers do not want to talk to reps', 55.4),
    ('Held back by too much manual work', 46.5),
    ('Current pipeline is weaker than last year', 39.6),
], unit='%', vmax=100, highlight=('Pipeline quota is higher than last year',)),
    f'Share of sellers agreeing with each statement in the {a(SALESLOFT, "Salesloft 2025 State of Pipeline Generation")} survey of 100+ sales reps, half full-cycle sellers and half SDRs or BDRs. Salesloft sells sales engagement software and the sample is small, so read this as a direction: targets are going up while buyers get harder to reach.')

fig2 = figure(2, table(['Source', 'Who owns it', 'How it fits a small team'], [
    ['<b>Inbound</b>', 'Marketing, or the founder until there is one', 'Slow to build, but compounds. Start with content that answers the questions your buyers already ask.'],
    ['<b>Outbound by SDRs or a provider</b>', 'SDRs, an outsourced team or an agent-based service', 'The most controllable source. You choose the accounts and the pace.'],
    ['<b>Sales-sourced</b>', 'Account executives prospecting their own accounts', 'Strong for a short list of high-value accounts, but competes with closing time.'],
    ['<b>Partners and referrals</b>', 'Founder, customer success, partners', 'Often the highest quality, but hard to scale on demand. Ask on purpose.'],
]), f'The four sources of pipeline, adapted from {a(KELLBLOG, "Dave Kellogg")}. A small team rarely runs all four well at once. Pick one primary source you control and one or two that support it.')

fig3 = figure(3, steps('Working back from the goal', [
    ('Opportunities', 'the number you need'),
    ('Meetings held', 'that become opps'),
    ('Meetings booked', 'allow for no-shows'),
    ('Conversations', 'that lead to a meeting'),
    ('Accounts', 'worked each week'),
], accent=('Opportunities',)),
    f'Start from the opportunities you need this quarter and work back to the weekly activity that produces them, the approach {a(A16Z, "a16z")} describes as reverse-engineering the funnel from your best reps. Use your own conversion rates at each step, not someone else\'s benchmark.')

POST = {
    'slug': 'pipeline-generation-strategy-small-sales-teams',
    'title': 'Pipeline generation strategy for small sales teams',
    'h1': 'Pipeline generation strategy for <em>small</em> sales teams',
    'description': 'A practical pipeline generation strategy for small B2B sales teams: choose your sources, work back from the number, target accounts with a reason to talk, build a weekly rhythm and use agents for leverage.',
    'category': 'Outbound',
    'date': '2026-12-03',
    'date_label': 'December 3, 2026',
    'hero_img': 'cover-pipeline-generation-strategy-small-sales-teams',
    'card_img': 'cover-pipeline-generation-strategy-small-sales-teams',
    'card_title': 'Pipeline generation strategy for small sales teams',
    'card_text': 'Choose your sources, work back from the number and build a weekly rhythm that fills the pipeline.',
    'takeaways': [
        'A pipeline generation strategy answers three questions: where opportunities will come from, how many you need from each source, and what the team does every week to create them.',
        'Small teams should pick one primary source they control, usually outbound, and support it with referrals and partners, rather than spreading thin across every channel.',
        'Set goals as a number of opportunities per source, then work back to the weekly accounts, conversations and meetings that produce them.',
        'Leverage comes from removing manual work: Salesloft found 46.5% of sellers are held back by it. Agents can take research and drafting, with a person approving what goes out.',
    ],
    'intro': (
        '<p>Small sales teams live and die by pipeline. With two or three sellers, or a founder still doing most of the selling, there is no marketing engine quietly filling the calendar and no spare capacity to waste on the wrong accounts. Yet the pressure is going up: in a 2025 Salesloft survey, 86.1% of sellers said their pipeline quota was higher than the year before.</p>'
        '<p>This guide lays out a pipeline generation strategy sized for small teams. It covers how to choose your sources, how to work back from the number, how to pick accounts, how to build a weekly rhythm, how to use referrals and partners, and where agents and outside help fit. Each section opens with the direct answer.</p>'
    ),
    'cta': {
        'inline_lead': 'Need steady pipeline without building a full SDR team?',
        'inline_text': 'Book a 30 minute call to see the Agent Base: AI agents find and research accounts with a reason to talk, and a dedicated Agent Base manager approves every email before it goes out.',
        'href': CAL,
        'target': EXT,
        'button': 'Book a call',
        'band_label': 'The Agent Base',
        'band_h2': 'Pipeline that <em>does not</em> depend on one person.',
        'band_text': 'Scout finds accounts with a buying signal, Lens researches them, Quill drafts the email and Echo sorts the replies. Your dedicated Agent Base manager approves every message, and you see each lead, reply and meeting on a live dashboard.',
    },
    'sections': [
        ('short-answer', 'What a pipeline generation strategy is', (
            '<p>A pipeline generation strategy is a plan for where your new sales opportunities will come from, how many you need from each source, and what your team will do every week to create them. For a small team, it should fit on one page and be reviewed every week.</p>'
            '<p>Many small teams do not have a strategy; they have habits. The founder takes referrals, a rep sends some emails when the calendar is quiet, and marketing posts on LinkedIn. That works until a big deal slips or a referral source dries up, and then there is nothing in the pipeline to replace it. Pipeline built this way rises and falls with luck.</p>'
            '<p>A real strategy replaces habits with three decisions:</p>'
            '<ul><li><b>Sources.</b> Which two or three channels will produce most of your opportunities this quarter.</li>'
            '<li><b>Numbers.</b> How many opportunities you need from each, based on your close rate and targets.</li>'
            '<li><b>Rhythm.</b> The weekly activity, owners and review that turn those numbers into meetings.</li></ul>'
            '<p>The rest of this guide takes each of these in turn, then adds the two things that make a small team punch above its size: better targeting and leverage from agents. If you are still deciding who your first sales hire should be, read ' + '<a href="/blog/hire-sdr-or-ae-first">should a founder hire an SDR or an AE first</a>' + ' alongside this.</p>'
        )),
        ('sources', 'Choose your sources, and do not spread too thin', (
            '<p>Most B2B pipeline comes from four sources: inbound marketing, outbound by SDRs, prospecting by account executives, and partners or referrals. A small team should pick one primary source it can control and support it with one or two others, instead of trying to run all four at once.</p>'
            + fig2 +
            '<p>Dave Kellogg, a long-time software CEO, ' + a(KELLBLOG, 'describes these four sources') + ' and argues each one should have an explicit goal. His example mix for a mid-sized enterprise software company leans heavily on marketing, but he stresses it varies widely: some companies get nearly all their pipeline from marketing, others almost none. Small teams usually sit at the other end, because inbound takes time to build.</p>'
            '<p>For most small B2B teams, the primary source ends up being outbound, for a simple reason: it is the one you can turn up or down. You choose the accounts, the message and the pace, and you see results in weeks rather than quarters. Inbound and referrals are often higher quality, but you cannot order more of them on demand.</p>'
            '<p>A practical split for a small team:</p>'
            '<ul><li><b>Primary:</b> outbound to a defined list of accounts, run every week.</li>'
            '<li><b>Support:</b> referrals and partners, asked for on purpose (see section 6).</li>'
            '<li><b>Long-term:</b> a small amount of content that answers your buyers\' real questions, so inbound grows over time.</li></ul>'
            '<p>Whatever you choose, write it down with an owner for each source. A source with no owner is a hope, not a plan.</p>'
        )),
        ('numbers', 'Work back from the number', (
            '<p>Set your pipeline goal as a number of opportunities per source, then work back to the weekly activity that produces them. This turns a vague target into something each person can act on every Monday.</p>'
            '<p>Kellogg\'s advice is to assign the goal "as a number of oppties, not a percentage". Telling outbound it owns "40% of pipeline" is hard to act on; telling it to create 12 qualified opportunities this quarter is clear. The partners at ' + a(A16Z, 'a16z describe the same idea') + ' as reverse-engineering the funnel: start from what your best reps close and work back to the opportunities, qualified meetings and outreach needed to get there.</p>'
            + fig3 +
            '<p><b>How to apply it.</b></p>'
            '<ol><li><b>Start from the target.</b> How many new deals do you need to close this quarter or next?</li>'
            '<li><b>Use your close rate.</b> If you close roughly one in four qualified opportunities, you need about four times as many opportunities as deals.</li>'
            '<li><b>Allow for meetings that do not convert.</b> Not every held meeting becomes an opportunity, and not every booked meeting is held.</li>'
            '<li><b>Translate to weekly activity.</b> How many conversations, and how many accounts worked, produce one booked meeting for you today?</li></ol>'
            '<p>Use your own numbers, even if you only have a few months of data. Benchmarks from other companies are a poor guide for a small team selling a specific offer to a specific market. If you do not track these steps yet, start now: a simple sheet with accounts, conversations, meetings booked, meetings held and opportunities is enough. Agree on what counts as a qualified meeting before you start, so every step is counted the same way.</p>'
        )),
        ('accounts', 'Pick accounts with a reason to talk now', (
            '<p>Small teams win by working fewer accounts better. Choose accounts that fit your ideal customer profile and show a visible reason to talk now, then research each one before the first touch.</p>'
            + fig1 +
            '<p>Buyers are harder to reach than ever. In the Salesloft survey, 55.4% of sellers named buyers not wanting to talk to sales reps as the top barrier to pipeline, and 76.2% said they were focusing on personalization and relevance. Gartner research found ' + a(GARTNER18, 'buyers spend around two-thirds of a B2B buying journey') + ' gathering and processing information, much of it without a rep involved. A generic message is easy to ignore; a message about something that just happened at their company is not.</p>'
            '<p>Write your target as two lists:</p>'
            '<ul><li><b>Fit:</b> industry, size, region, the roles that buy and the roles that use.</li>'
            '<li><b>Timing:</b> signals that make them more likely to need you now, such as hiring for a related role, new funding, a new leader, a new market, or adopting a tool that works with yours.</li></ul>'
            '<p>Then cap the list to what your team can research properly. A rep with 50 well-chosen accounts can learn enough about each to say something specific. A rep with 1,000 contacts can only send templates, and buyers notice.</p>'
            '<p><b>What to watch.</b> Reply and meeting rates by segment and by signal. After a few weeks, you will know which signals actually produce conversations for your offer, and you can narrow the list further.</p>'
        )),
        ('rhythm', 'Build a weekly rhythm', (
            '<p>Pipeline is built by a steady weekly rhythm, not by bursts when the calendar looks empty. Block time for prospecting, run a defined sequence on every account and review the numbers together once a week.</p>'
            '<p>The a16z piece describes "pipeline day" as a recurring block when the whole team prospects together, with leaders prospecting alongside reps, and it gives example weekly targets for each seller covering target accounts, live conversations, emails and calls. Your numbers will differ, but the principle holds: write the weekly activity down and protect the time for it.</p>'
            '<p>A simple rhythm for a small team:</p>'
            '<ul><li><b>Monday:</b> refresh the account list with new signals and assign accounts.</li>'
            '<li><b>Two or three focused blocks a week:</b> research, calls and emails, with notifications off.</li>'
            '<li><b>Every account gets a sequence:</b> several touches across email, phone and LinkedIn over about two weeks.</li>'
            '<li><b>Friday:</b> a short review of accounts worked, conversations, meetings booked and held, and opportunities created.</li></ul>'
            '<p>Persistence is where small teams most often lose pipeline. The ' + a(COGNISM, 'Cognism State of Cold Calling 2025') + ' found teams reached 93% of their eventual conversations by the third call attempt. One email and one call, then moving on, leaves most conversations unhad.</p>'
            '<p>The review matters as much as the activity. If meetings are booked but not held, fix reminders and confirmations. If meetings are held but rarely become opportunities, fix targeting or the qualification definition. If conversations are low, fix the message or the list. The weekly numbers tell you which.</p>'
        )),
        ('referrals', 'Ask for referrals and partners on purpose', (
            '<p>Referrals and partners are often the best source of pipeline for small B2B companies, but they only scale when you ask for them on purpose. Treat them as a source with an owner and a weekly action, not as something that happens to you.</p>'
            '<p>In a ' + a(HUBSPOT, 'HubSpot survey of 347 salespeople') + ', 90% of them at companies with fewer than 100 employees, referrals, word of mouth and networking all ranked among the top sources of qualified leads, behind inbound marketing. Those respondents were HubSpot users, so inbound is likely overrepresented, but the point stands: for small companies, relationships produce a large share of good pipeline.</p>'
            '<p>Ways to turn that into a repeatable source:</p>'
            '<ul><li><b>Ask at the right moments.</b> After a successful onboarding, a renewal or a result the customer is happy about, ask who else should hear about it.</li>'
            '<li><b>Make it easy.</b> Offer a short intro note the customer can forward, rather than asking them to write one.</li>'
            '<li><b>Map partners.</b> List the firms that sell to the same buyers without competing with you, such as agencies, consultants and complementary software. Meet one each week.</li>'
            '<li><b>Give before you ask.</b> Refer business to partners when you can, and share what you learn about the market.</li>'
            '<li><b>Track it.</b> Count referral and partner opportunities in your weekly review, like any other source.</li></ul>'
            '<p>Referrals rarely fill a pipeline on their own, which is why they work best supporting a primary outbound motion. But a referred meeting often closes faster than a cold one, so a small, steady flow is worth the effort.</p>'
        )),
        ('leverage', 'Get leverage from agents and outside help', (
            '<p>A small team cannot win on volume, so it has to win on leverage: removing manual work so sellers spend more time in conversations. AI agents and outside help can take the research, list building, drafting and admin, as long as a person decides what goes out.</p>'
            '<p>Manual work is a real drag on pipeline. In the Salesloft survey, 46.5% of sellers said they were held back by too much of it. Salesforce\'s ' + a(SF26, '2026 State of Sales') + ' found 54% of sales teams already use AI agents, with prospecting among the most common uses. The risk is using agents to send far more of the same generic email, which makes the "buyers do not want to talk to us" problem worse.</p>'
            '<p>The Agent Base is built for this. Each agent does one job, and a dedicated Agent Base manager sits in the middle:</p>'
            '<ul><li><b>Scout</b> finds accounts that fit your profile and show a reason to talk now. <b>Lens</b> researches each one.</li>'
            '<li><b>Quill</b> drafts each email in your voice, and the dedicated Agent Base manager edits or approves it. <b>Relay</b> sends at a safe pace.</li>'
            '<li><b>Echo</b> sorts replies and drafts answers, and <b>Atlas</b> writes a brief for every booked meeting.</li></ul>'
            '<p>You see every lead, email, reply and meeting on a live dashboard, so the outbound source in your plan has a clear owner and clear numbers. Your sellers keep the conversations and the closing.</p>'
            '<p>If you would rather add your own people, our ' + '<a href="/talent">talent team</a>' + ' places bilingual SDRs from Latin America who work US hours. Either way, get the strategy on paper first, so whoever runs outbound is working toward a clear number. If you are weighing those options, see ' + '<a href="/blog/outsourced-sdr-vs-in-house-sdr">outsourced SDR vs in-house SDR</a>' + '.</p>'
        )),
    ],
    'conclusion': (
        '<p>A small team does not need a complex pipeline plan. It needs a clear one, run every week. Here is the short version:</p>'
        '<ol><li><b>Choose your sources:</b> one primary source you control, usually outbound, supported by referrals and partners.</li>'
        '<li><b>Work back from the number:</b> set goals as opportunities per source, then translate them into weekly activity.</li>'
        '<li><b>Pick accounts with a reason to talk now,</b> and cap the list to what you can research properly.</li>'
        '<li><b>Build a weekly rhythm:</b> protected prospecting time, a multi-touch sequence for every account, and a Friday review.</li>'
        '<li><b>Ask for referrals on purpose,</b> with an owner and a weekly action.</li>'
        '<li><b>Get leverage from agents,</b> with a person approving what goes out.</li></ol>'
        '<p>If you want to see how the Agent Base would run the outbound part of your plan, <a href="' + CAL + '"' + EXT + '>book a call</a>.</p>'
    ),
    'faq': [
        ('What is a pipeline generation strategy?',
         'It is a plan for where your new sales opportunities will come from, how many you need from each source and what your team will do every week to create them. For a small team it should fit on one page and be reviewed weekly.'),
        ('What are the main sources of B2B pipeline?',
         'Inbound marketing, outbound by SDRs or a provider, prospecting by account executives, and partners or referrals. Small teams usually do best with one primary source they control, often outbound, supported by referrals and partners.'),
        ('How do I set pipeline targets for a small team?',
         'Start from the deals you need to close, use your own close rate to find the opportunities you need, and work back to meetings, conversations and accounts per week. Set the goal as a number of opportunities per source, not a percentage.'),
        ('How many accounts should a small team target?',
         'Only as many as you can research properly. A rep who knows why each account should talk now will book more meetings from a short list than from a long list of contacts who all get the same template.'),
        ('How often should we review pipeline?',
         'Weekly. Look at accounts worked, conversations, meetings booked and held, and opportunities created by source. Each number points to a different fix, from the list to the message to reminders.'),
        ('Is outbound still worth it for small B2B teams?',
         'Yes, when it is targeted. Outbound is the source you can turn up or down, and it shows results in weeks. It works best with accounts chosen for a reason to talk now and a message specific to each one.'),
        ('Can AI agents generate pipeline for a small team?',
         'They can take much of the work behind it, such as finding and researching accounts, drafting emails and sorting replies. A person should approve what goes out, because generic volume makes buyers less willing to talk.'),
    ],
}
