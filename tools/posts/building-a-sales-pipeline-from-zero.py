# Spec for blog/building-a-sales-pipeline-from-zero.html. Build: python3 tools/blogkit.py tools/posts/building-a-sales-pipeline-from-zero.py
EXT = ' target="_blank" rel="noopener"'
CAL = 'https://cal.com/vero-grados-bl-agency/bl-meetings'


def a(href, text):
    return f'<a href="{href}"{EXT}>{text}</a>'


SIXSENSE = 'https://www.saastr.com/5-interesting-learnings-from-6senses-2026-b2b-buyer-experience-report-92-of-winners-were-on-the-day-1-shortlist-82-of-buyers-picked-their-pre-contact-favorite-and-llm-use-fell-to-81/'
GARTNER_REPFREE = 'https://www.gartner.com/en/newsroom/press-releases/2026-03-09-gartner-sales-survey-finds-67-percent-of-b2b-buyers-prefer-a-rep-free-experience'
GARTNER_VALIDATE = 'https://www.gartner.com/en/newsroom/press-releases/2026-05-20-gartner-survey-finds-sixty-nine-percent-of-b-two-b-buyers-turn-to-sales-reps-to-validate-ai-generated-insights'
SALESFORCE = 'https://www.salesforce.com/blog/sales/pipeline-coverage/'
BRIDGE = 'https://bridgegroupinc.com/research/sdr-tenure-and-ramp-time'

fig1 = figure(1, bar_chart('How much of a B2B purchase is decided before a seller is contacted, 6sense 2026', [
    ('Winner on day 1 shortlist', 91.7),
    ('Shortlist set before contact', 91.4),
    ('Needs set before contact', 84.8),
    ('Buyer made first contact', 82.2),
    ('Pre-contact favorite won', 82),
], unit='%', vmax=100, highlight=('Winner on day 1 shortlist',)),
    f'Share of buying journeys, from the 6sense 2026 Global B2B Buyer Experience Report, as summarized by {a(SIXSENSE, "SaaStr")}. Buyers reached out to a seller about 59% of the way through the cycle. A pipeline built from zero has to reach buyers before that shortlist is set.')

fig2 = figure(2, steps('The first outbound motion for a new pipeline', [
    ('Profile', 'Who, and why now'),
    ('List', 'A few hundred'),
    ('Reason', 'One per account'),
    ('Reach out', 'Several channels'),
    ('Qualify', 'Sort the replies'),
    ('Review', 'Every week'),
], accent=('Reason',)),
    'Six steps, run in this order every week. The reason to contact each account (amber) is the step most teams skip, and it decides whether anyone replies.')

fig3 = figure(3, table(['Stage', 'What has to be true to enter it', 'Who moves it'], [
    ['<b>1. Target</b>', 'The account fits your profile and you have a named contact.', 'Whoever builds the list'],
    ['<b>2. Engaged</b>', 'The contact replied, took a call or asked a question. Opens and clicks do not count.', 'SDR or founder'],
    ['<b>3. Meeting held</b>', 'A first call happened with someone who has the problem you solve.', 'SDR or founder'],
    ['<b>4. Qualified</b>', 'The buyer confirmed the problem, a reason to act this quarter and who else decides.', 'AE or founder'],
    ['<b>5. Proposal</b>', 'The buyer asked for a proposal or plan and agreed on a date to review it.', 'AE or founder'],
    ['<b>6. Closed</b>', 'Signed, or a clear no with the reason written down.', 'AE or founder'],
]), 'A starter set of six stages with entry criteria written as facts, not feelings. Change the wording to fit your sale, but keep every criterion something a second person could check.')

POST = {
    'slug': 'building-a-sales-pipeline-from-zero',
    'title': 'Building a sales pipeline from zero: a 90-day plan for small B2B teams',
    'h1': 'Building a sales pipeline from <em>zero</em>',
    'description': 'How to build a B2B sales pipeline from nothing: define who you sell to, set stages with clear entry criteria, pick two sources, run a first outbound motion and measure it in the first 90 days.',
    'category': 'Outbound',
    'date': '2026-12-10',
    'date_label': 'December 10, 2026',
    'hero_img': 'cover-building-a-sales-pipeline-from-zero',
    'card_img': 'cover-building-a-sales-pipeline-from-zero',
    'card_title': 'Building a sales pipeline from zero',
    'card_text': 'Who to target, what your stages mean, two sources to start with and a 90-day plan from an empty CRM.',
    'takeaways': [
        'A pipeline is a list of real conversations with buyers, each in a stage you can check. Building one from zero starts with deciding who you sell to and why they would act now, not with buying a tool.',
        'Most B2B buyers rank their shortlist before they talk to anyone. In the 6sense 2026 study the winner was on the day 1 shortlist in about 92% of journeys, so outbound has to reach buyers early.',
        'Start with two sources of pipeline, usually your network and one outbound channel, and run them every week before adding more.',
        'Measure stage conversion and time in stage from the first week. Pipeline coverage targets like 3x only mean something once you know your own win rate and cycle length.',
    ],
    'intro': (
        '<p>Every small B2B company reaches the same moment. The first customers came from the founder\'s network, a few referrals and some luck, and now the CRM is empty or full of names nobody has spoken to. Revenue next quarter depends on conversations that have not started yet.</p>'
        '<p>This guide shows how to build a sales pipeline from that starting point. It covers what a pipeline actually is, how to decide who to target, how to define stages so the numbers mean something, which sources to start with, how to run a first outbound motion, what to measure and a 90-day plan that ties it together.</p>'
    ),
    'cta': {
        'inline_lead': 'Starting a pipeline from an empty CRM?',
        'inline_text': 'Book a call and we will show you the Agent Base: AI agents find and research accounts and draft the emails, and a dedicated Agent Base manager approves every message before it goes out.',
        'href': CAL,
        'target': EXT,
        'button': 'Book a call',
        'band_label': 'The Agent Base',
        'band_h2': 'A pipeline you can <em>see</em> being built.',
        'band_text': 'Scout finds the accounts, Lens researches them and Quill drafts the email. Your dedicated Agent Base manager approves every message, Echo sorts the replies and you watch it all on a live dashboard.',
    },
    'sections': [
        ('what-a-pipeline-is', 'What a sales pipeline is, and what "from zero" really means', (
            '<p>A sales pipeline is the set of open conversations with potential buyers, each sitting in a stage that tells you how close it is to a decision. Building one from zero means creating those conversations on purpose, every week, instead of waiting for them to arrive.</p>'
            '<p>The word gets used loosely, so it helps to separate three things that are often mixed together:</p>'
            '<ul><li><b>A list</b> is a set of companies and contacts you could talk to. It is raw material, not pipeline.</li>'
            '<li><b>A pipeline</b> is the subset of that list where a real person has engaged: replied, taken a call, asked a question. Every entry has a stage and a next step.</li>'
            '<li><b>A forecast</b> is your best estimate of which pipeline will close and when. It only becomes useful after a few months of honest stage data.</li></ul>'
            '<p>Teams starting from zero often have a large list and call it a pipeline. The CRM shows hundreds of "leads", but nobody has spoken to most of them, so the numbers predict nothing. The first job is to be strict about what counts.</p>'
            '<p><b>Why it matters now.</b> B2B buyers do much of their work alone. Gartner found in a 2025 survey of 646 buyers that ' + a(GARTNER_REPFREE, '67% prefer a rep-free experience') + '. Yet the same research program found that ' + a(GARTNER_VALIDATE, '69% of buyers prefer to validate AI-generated insights with a sales rep') + '. Buyers still want to talk to someone; they just want to arrive informed and on their terms. A pipeline built from zero has to earn a place in that research, early.</p>'
                    )),
        ('who-to-target', 'Start with who you sell to and why they would act now', (
            '<p>Write down the companies you can win and the event that makes them ready to buy, before you build a single list. A pipeline built on a vague target fills with conversations that never close, and the team learns nothing from them.</p>'
            '<p>Start with what you already know. Look at your first customers, your best conversations and the deals you lost, and answer four questions:</p>'
            '<ol><li><b>What kind of company bought?</b> Industry, size, location and how they sell. Be specific enough that two people would build the same list.</li>'
            '<li><b>Who felt the problem?</b> The title of the person who first agreed to talk, and the title of the person who signed. They are often different.</li>'
            '<li><b>What happened just before they bought?</b> A new hire, a funding round, a missed target, a new market, a tool they outgrew. This is your "why now".</li>'
            '<li><b>Who looked like a fit but never bought?</b> The pattern in your losses is as useful as the pattern in your wins.</li></ol>'
            '<p><b>Keep the first profile narrow.</b> One industry and one buyer title is enough to start. A narrow profile makes every later step easier: the list is cleaner, the message is sharper and the results are easier to read. You can widen it once one segment is producing meetings.</p>'
            '<p><b>Turn "why now" into signals you can find.</b> A trigger such as "they are hiring their first sales rep" or "they just opened a US office" can be checked on job boards, news and company pages. Signals give you a reason to reach out this month, which is what turns a cold list into a short list of accounts worth contacting.</p>'
                    )),
        ('stages', 'Define your stages and entry criteria before the first deal', (
            '<p>Choose five or six stages and write down what has to be true for a deal to enter each one. Entry criteria written as checkable facts are what make a pipeline honest, because they stop deals from moving forward on optimism.</p>'
            + fig3 +
            '<p><b>Use facts, not feelings.</b> "Interested" is a feeling. "Asked how the rollout would work and agreed to a second call" is a fact. If two people on the team could look at the same deal and disagree about its stage, the criterion needs rewriting.</p>'
            '<p><b>Separate engagement from qualification.</b> A first meeting tells you someone has the problem. Qualification tells you they have a reason to act soon and you know who else decides. Keeping these apart shows you where deals stall, which is the most useful thing a young pipeline can tell you.</p>'
            '<p><b>Write down what "qualified meeting" means.</b> If anyone other than the founder will book meetings, whether an in-house SDR, an agency or AI agents, agree on the definition in writing before the first email goes out. Most disputes about outbound results are really disputes about what counted as a meeting.</p>'
            '<p><b>Record why deals close lost.</b> A short, fixed list of reasons (no budget this year, chose a competitor, no clear owner, went quiet) turns every lost deal into data. After a quarter, the pattern tells you whether to change the profile, the message or the offer.</p>'
                    )),
        ('sources', 'Choose two sources of pipeline, not six', (
            '<p>Start with two sources and run them consistently: usually your existing network and one outbound channel. Spreading a small team across every channel at once produces a little activity everywhere and not enough data anywhere to learn from.</p>'
            '<p><b>Why outbound belongs in the first two.</b> Inbound demand takes time to build, and buyers make up their minds early. The 6sense 2026 Global B2B Buyer Experience Report, ' + a(SIXSENSE, 'summarized by SaaStr') + ', found that buyers first contacted a seller about 59% of the way through their cycle, and that the eventual winner was on the day 1 shortlist in 91.7% of journeys.</p>'
            + fig1 +
            '<p>For a company nobody has heard of yet, those numbers are a warning. If you wait for buyers to find you, most of them will have picked a shortlist without you. Outbound is how a new vendor gets into the research early: a relevant email, call or message that arrives when the buyer is starting to look.</p>'
            '<p><b>The common starting sources:</b></p>'
            '<ul><li><b>Founder network and referrals.</b> Past colleagues, investors, early customers and their peers. The fastest source to start, and usually the one that runs out first.</li>'
            '<li><b>Outbound email.</b> Scales well once the list and message are right, but needs careful setup of domains and sending volume to stay out of spam.</li>'
            '<li><b>Cold calling.</b> Slower per contact, but gives fast, direct feedback on your message. Especially useful when buyers are hard to reach by email.</li>'
            '<li><b>LinkedIn.</b> Works well alongside email and calls, particularly when the founder posts about the problem the product solves.</li>'
            '</ul>'
                    )),
        ('first-outbound-motion', 'Build the first outbound motion', (
            '<p>A first outbound motion has six steps: define the profile, build a list of a few hundred accounts, find one reason to contact each one, reach out across email, phone and LinkedIn, qualify replies against your definition and review the results every week. Run it as a weekly cycle, not a one-off campaign.</p>'
            + fig2 +
            '<p><b>List.</b> Start with a few hundred accounts that match the profile exactly, rather than thousands that roughly match. A small, clean list lets you write better messages and read the results clearly.</p>'
            '<p><b>Reason.</b> For each account, find one specific reason to reach out now: a signal from the profile work, a job post, a product launch, a public comment by the buyer. This step takes the most time and makes the biggest difference. A message with a real reason reads like a note from someone paying attention; one without reads like a template.</p>'
            '<p><b>Reach out.</b> Use a short sequence across channels: an email that leads with the reason, a call a few days later, a LinkedIn touch and one or two follow-ups that add something new. Keep each message short and end with one easy question.</p>'
            '<p><b>Qualify.</b> When someone replies, sort the reply quickly: interested, not now, wrong person, not a fit. Answer the interested ones the same day and log every reply against your stages.</p>'
            '<p><b>Review.</b> Once a week, look at what was sent, who replied and why, and change one thing: the profile, the reason, the message or the channel. One change at a time keeps the results readable.</p>'
            '<p><b>Who does the work.</b> Founders can run this for a while, but it competes with everything else they do. The usual next step is an SDR, an outside agency or a mix of AI agents and people. Our own model, the Agent Base, splits the work between AI agents and a person: Scout finds accounts that fit the profile, Lens researches each one for a reason to reach out, Quill drafts the email, and a dedicated Agent Base manager reads and approves every message before Relay sends it. Whatever model you choose, make sure a person who understands your buyer reviews what goes out in your name.</p>'
        )),
        ('measure', 'Measure the pipeline you have: conversion, time in stage and coverage', (
            '<p>In the first months, measure stage conversion rates and time in each stage, not just the total pipeline. These two numbers tell you where deals stall and how long your cycle really is, which you need before any coverage target means anything.</p>'
            '<p><b>Activity and response.</b> Track accounts contacted, replies and positive replies per week, by source.</p>'
            '<p><b>Stage conversion.</b> For each stage, what share of deals moves to the next one? A young pipeline that converts well from meeting to qualified but poorly from qualified to proposal has a different problem from one that cannot get meetings at all.</p>'
            '<p><b>Time in stage.</b> How many days do deals sit in each stage? Deals that sit far longer than average are usually dead and should be closed lost with a reason, so the pipeline stays honest.</p>'
            '<p><b>Coverage, with care.</b> Pipeline coverage compares open pipeline to the revenue target for a period. The common rule of thumb is that pipeline should be three times quota. Salesforce published a piece arguing that ' + a(SALESFORCE, '"the 3x pipeline coverage ratio works only when your win rate is exactly 33% and your sales cycle is exactly one year"') + ', and that coverage should be calculated from your own win rate and cycle length instead. For a team starting from zero, that means coverage is a number to calculate after a quarter or two of real data, not a target to chase in week one.</p>'
            '<p><b>Expect a ramp.</b> New pipeline takes time to show results, and so do new people. The Bridge Group\'s ' + a(BRIDGE, 'research on SDR tenure and ramp') + ' puts average SDR ramp at about three months. Plan for the first quarter to be mostly learning, with meetings building through it, and judge the motion on trends rather than on the first few weeks.</p>'
                    )),
        ('ninety-days', 'A 90-day plan from an empty CRM to a repeatable pipeline', (
            '<p>Spend the first two weeks on the profile, stages and setup, weeks three to eight running the first outbound motion and reviewing it weekly, and weeks nine to twelve keeping what works and adding a second segment or channel. By day 90 you should know who replies, why, and how long your deals take.</p>'
            '<p><b>Weeks 1 and 2: foundations.</b></p>'
            '<ul><li>Write the target profile and the "why now" signals.</li>'
            '<li>Define stages, entry criteria and the qualified meeting definition.</li>'
            '<li>Set up the CRM or spreadsheet, and, for email, separate sending domains warmed up gradually.</li>'
            '<li>Build the first list and research the reason to contact each account.</li></ul>'
            '<p><b>Weeks 3 to 8: run and learn.</b></p>'
            '<ul><li>Work the network and the outbound channel every week, at a steady pace.</li>'
            '<li>Answer replies the same day and log every one against your stages.</li>'
            '<li>Hold the weekly review and change one thing at a time.</li>'
            '<li>Close lost deals with a reason instead of letting them sit.</li></ul>'
            '<p><b>Weeks 9 to 12: make it repeatable.</b></p>'
            '<ul><li>Write down the message, sequence and signals that produced replies.</li>'
            '<li>Add a second segment or a second channel, not both.</li>'
            '<li>Calculate early conversion rates and time in stage from your own data.</li>'
            '<li>Decide who will run the motion from here: the founder, a hire, a partner or a mix.</li></ul>'
            '<p><b>What a good day 90 looks like.</b> Not a full pipeline, but a working system: a profile you trust, stages everyone reads the same way, at least one source producing conversations each week and enough data to see where deals stall. That system is what lets you add people or budget later with confidence that more input will produce more pipeline.</p>'
        )),
    ],
    'conclusion': (
        '<p>A pipeline built from zero is less about volume and more about a weekly habit of starting real conversations and learning from them.</p>'
        '<ol><li><b>Be strict about what counts.</b> A list is not a pipeline; only engaged buyers in a checkable stage are.</li>'
        '<li><b>Start narrow:</b> one industry, one buyer, one clear reason why they would act now.</li>'
        '<li><b>Write stages as facts,</b> agree on what a qualified meeting is and record why deals close lost.</li>'
        '<li><b>Run two sources,</b> usually your network and one outbound channel, every week.</li>'
        '<li><b>Give every message a reason,</b> keep sequences short and review results weekly.</li>'
        '<li><b>Measure conversion and time in stage first,</b> and calculate coverage from your own data later.</li>'
        '<li><b>Use the first 90 days to build a system,</b> not to fill a forecast.</li></ol>'
        '<p>If you want to see how AI agents and a dedicated Agent Base manager can run the research, writing and sending while you keep control of the profile and the message, <a href="' + CAL + '"' + EXT + '>book a call</a> and we will walk you through the Agent Base.</p>'
    ),
    'faq': [
        ('How do you build a sales pipeline from scratch?',
         'Define who you sell to and why they would buy now, set five or six stages with clear entry criteria, choose two sources (usually your network and one outbound channel), run outreach every week with a specific reason for each account, and review conversion and time in stage weekly.'),
        ('How long does it take to build a sales pipeline?',
         'Expect about a quarter before a new pipeline is predictable. The first two weeks go to setup, the next six to running and learning, and the last month to keeping what works. New SDRs typically need around three months to ramp as well.'),
        ('What are the stages of a B2B sales pipeline?',
         'A simple starter set is target, engaged, meeting held, qualified, proposal and closed. What matters more than the names is that each stage has an entry criterion written as a fact someone else could check.'),
        ('Is 3x pipeline coverage the right target?',
         'Only as a rough starting point. The right coverage depends on your own win rate and sales cycle length, so a team starting from zero should calculate it after a quarter or two of real stage data rather than chase a fixed multiple.'),
        ('Should a new company rely on inbound or outbound for pipeline?',
         'Usually both, but outbound first. Inbound takes time to build, and most B2B buyers rank a shortlist before contacting any seller. Outbound is how a new vendor reaches buyers early enough to be considered.'),
        ('Who should build the pipeline: the founder, an SDR or an agency?',
         'The founder usually builds the first version, because they know the buyer best. After that, an SDR, an outside team or a mix of AI agents and people can run it. Whoever does it, a person who understands your buyer should review every message sent in your name.'),
        ('What is the difference between a lead list and a pipeline?',
         'A lead list is a set of companies and contacts you could talk to. A pipeline only includes the ones where a real person has engaged, each in a defined stage with a next step and a date.'),
    ],
}
