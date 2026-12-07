# Spec for blog/outbound-sales-2026.html. Build: python3 tools/blogkit.py tools/posts/outbound-sales-2026.py
EXT = ' target="_blank" rel="noopener"'
CAL = 'https://cal.com/vero-grados-bl-agency/bl-meetings'


def a(href, text):
    return f'<a href="{href}"{EXT}>{text}</a>'


GARTNER_REPFREE = 'https://www.gartner.com/en/newsroom/press-releases/2026-03-09-gartner-sales-survey-finds-67-percent-of-b2b-buyers-prefer-a-rep-free-experience'
GARTNER_VALIDATE = 'https://www.gartner.com/en/newsroom/press-releases/2026-05-20-gartner-survey-finds-sixty-nine-percent-of-b-two-b-buyers-turn-to-sales-reps-to-validate-ai-generated-insights'
GARTNER_CONFLICT = 'https://www.gartner.com/en/newsroom/press-releases/2025-05-07-gartner-sales-survey-finds-74-percent-of-b2b-buyer-teams-demonstrate-unhealthy-conflict-during-the-decision-process'
GARTNER_IRRELEVANT = 'https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-sales-survey-finds-61-percent-of-b2b-buyers-prefer-a-rep-free-buying-experience'
FORRESTER = 'https://www.digitalcommerce360.com/2026/01/22/forrester-b2b-buying-ai-2026/'
GOOGLE = 'https://support.google.com/a/answer/14229414'
FTC = 'https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business'
GONG = 'https://www.gong.io/blog/cold-call-stats'
LINKEDIN = 'https://business.linkedin.com/it/it/advertise/resources/b2b-institute/b2b-research/trends/95-5-rule'
TECHCRUNCH = 'https://techcrunch.com/2024/12/26/ai-sdr-startups-are-booming-so-why-are-vcs-wary'

fig1 = figure(1, bar_chart('What B2B buyers told Gartner in recent surveys', [
    ('Buying teams with unhealthy conflict', 74),
    ('Avoid suppliers with irrelevant outreach', 73),
    ('Validate AI insights with a sales rep', 69),
    ('Prefer a rep-free experience', 67),
    ('Used AI during a recent purchase', 45),
], unit='%', vmax=100, highlight=('Validate AI insights with a sales rep',)),
    f'Five numbers from four Gartner surveys of 632 to 646 B2B buyers each, fielded in 2024 and 2025. Buyers want fewer generic sales touches, but most still turn to a rep who can help them check what they found. Sources: {a(GARTNER_CONFLICT, "Gartner, May 2025")}, {a(GARTNER_IRRELEVANT, "Gartner, June 2025")}, {a(GARTNER_VALIDATE, "Gartner, May 2026")} and {a(GARTNER_REPFREE, "Gartner, March 2026")}.')

fig2 = figure(2, table(['Channel', 'What it is good for in 2026', 'What breaks it'], [
    ['<b>Email</b>', 'Reaching many well-chosen accounts with a specific, researched reason to talk.', 'Volume without research, missing authentication, spam complaints.'],
    ['<b>Phone</b>', 'Fast conversations with senior buyers and markets that still pick up.', 'Weak openers, no clear reason for calling, calling the wrong role.'],
    ['<b>LinkedIn</b>', 'Warming a contact before or after an email, and showing who is behind the message.', 'Automated connection spam and pitches in the first message.'],
    ['<b>Signals</b>', 'Choosing who to contact now: new leaders, funding, hiring, launches.', 'Treating any event as a signal, or using it as a gimmick in the opening line.'],
    ['<b>Human review</b>', 'Catching wrong facts, wrong tone and wrong accounts before a buyer sees them.', 'Skipping it to send more.'],
]), 'The parts of a 2026 outbound motion and what each one is for. No single channel carries the program on its own; the work is in choosing the account and the reason before choosing the channel.')

fig3 = figure(3, steps('How an outbound motion runs, week to week', [
    ('Target', 'ICP and accounts'),
    ('Signal', 'Why now'),
    ('Research', 'One account'),
    ('Write', 'One reason'),
    ('Review', 'A person checks'),
    ('Follow up', 'Replies and calls'),
], accent=('Review',)),
    'The six steps behind every outbound meeting. The review step (amber) is the one most teams cut when they scale, and it is the one buyers notice most when it is missing.')

POST = {
    'slug': 'outbound-sales-2026',
    'title': 'Outbound sales in 2026: how it works now',
    'h1': 'Outbound sales in 2026: how it <em>works</em> now',
    'description': 'How outbound sales works in 2026: what changed for buyers and inboxes, which channels still book meetings, the step by step motion, where AI helps, where a person still decides, and how to measure it.',
    'category': 'Outbound',
    'date': '2026-12-07',
    'date_label': 'December 7, 2026',
    'hero_img': 'cover-outbound-sales-2026',
    'card_img': 'cover-outbound-sales-2026',
    'card_title': 'Outbound sales in 2026: how it works now',
    'card_text': 'What changed for buyers and inboxes, which channels still work, and where a person still decides.',
    'takeaways': [
        'Outbound sales still works in 2026, but the version that works is smaller and more precise: fewer accounts, a real reason to write to each one, and a person checking every message.',
        'Buyers research alone and use AI, yet most still want a rep who can help them check what they found. Outreach that adds something earns a reply; generic outreach gets avoided.',
        'Inbox providers now enforce sender rules on authentication, unsubscribes and spam complaints. Volume first programs burn their domains before they book meetings.',
        'AI agents are good at finding accounts, research, drafting and sorting replies. A person still decides what is sent, what counts as a good meeting and when to stop.',
    ],
    'intro': (
        "<p>Outbound sales is the work of starting conversations with companies that have not contacted you yet. In 2026 it still books meetings for B2B companies of every size, but the rules have changed. Buyers do more research on their own, inboxes are stricter about who gets through, and AI has made it cheap to send more email than anyone can read.</p>"
        "<p>This guide explains how outbound works now: what changed, which channels still carry their weight, the motion a good team runs every week, where AI agents help and where a person still has to decide, and how to measure the result. Each section starts with the direct answer.</p>"
    ),
    'cta': {
        'inline_lead': 'Rebuilding your outbound for 2026?',
        'inline_text': 'Book a 30 minute call to see the Agent Base: AI agents find, research and draft, and a dedicated Agent Base manager approves every email before it reaches a buyer.',
        'href': CAL,
        'target': EXT,
        'button': 'Book a call',
        'band_label': 'The Agent Base',
        'band_h2': 'Outbound that fits <em>2026</em>, checked by a person.',
        'band_text': 'Scout finds accounts with a reason to talk, Lens researches them and Quill drafts the email. Your dedicated Agent Base manager approves every message, Relay sends it at a safe pace and Echo sorts every reply.',
    },
    'sections': [
        ('what-is-outbound', 'What outbound sales means in 2026', (
            "<p>Outbound sales means your team reaches out first, by email, phone or LinkedIn, to companies that fit your ideal customer profile but have not raised their hand. Inbound waits for the buyer to arrive; outbound chooses the buyer and starts the conversation.</p>"
            "<p>That definition has not changed. What has changed is what a good outbound program looks like. Five years ago many teams treated outbound as a numbers game: buy a large list, load a long sequence and send as much as the tools allowed. In 2026 that approach mostly produces unread email, spam complaints and damaged domains.</p>"
            "<p>The programs that work today share three traits:</p>"
            "<ul><li><b>A narrow target.</b> A clear ideal customer profile and a list of accounts small enough that each one can be checked before anyone writes to it.</li>"
            "<li><b>A reason to write now.</b> A trigger such as a new leader, a funding round, an expansion or a set of open roles that makes the message relevant this month, not in general.</li>"
            "<li><b>A person accountable for quality.</b> Someone who reads what goes out, owns the definition of a good meeting and stops what is not working.</li></ul>"
            "<p>Outbound also has a different job than it used to. LinkedIn's B2B Institute popularized the " + a(LINKEDIN, '95:5 rule') + ": at any moment, roughly 95% of the companies that could buy from you are not in market, and only about 5% are. Outbound reaches both groups. For the 5%, a good email arrives at the right moment and becomes a meeting. For the 95%, a good email is an introduction they remember when the need appears. A bad one is a reason to ignore you later.</p>"
            "<p>That is why the quality bar matters more than the volume bar. Every message is sent in your company's name, to the exact people you most want as customers.</p>"
        )),
        ('buyers-changed', 'What changed on the buyer side', (
            "<p>Buyers now do most of their research before talking to a seller, often with AI tools, and many say they would rather skip the rep altogether. Yet most still turn to a rep to check what they found, which means outreach that adds real knowledge is welcome and outreach that adds nothing is avoided.</p>"
            "<p>The numbers are consistent across recent research. Gartner found that " + a(GARTNER_REPFREE, '67% of B2B buyers prefer a rep-free experience') + ", in a survey of 646 buyers fielded in August and September 2025, and that 45% had used AI during a recent purchase. In a separate " + a(GARTNER_VALIDATE, 'Gartner survey') + ", 69% of buyers said they turn to sales reps to validate AI-generated insights. The two findings fit together: buyers do not want a pitch, they want help deciding.</p>"
            + fig1 +
            "<p><b>Buying groups are bigger and less aligned.</b> According to " + a(FORRESTER, "Forrester's State of Business Buying, 2026") + ", as reported by Digital Commerce 360, an average purchase is influenced by 13 internal stakeholders and nine external participants. Gartner found that " + a(GARTNER_CONFLICT, '74% of B2B buyer teams show unhealthy conflict') + " during the decision, and that groups that reach consensus are 2.5 times more likely to report a high-quality deal.</p>"
            "<p>For outbound, this changes three things:</p>"
            "<ul><li><b>You rarely reach the whole decision in one email.</b> A first meeting with one person is the start of a multi-threaded conversation, not the end of the outbound job.</li>"
            "<li><b>Irrelevance has a cost.</b> Gartner reported that " + a(GARTNER_IRRELEVANT, '73% of buyers actively avoid suppliers who send irrelevant outreach') + ". A careless sequence does not just fail; it can close a door.</li>"
            "<li><b>Useful beats clever.</b> The message that wins is the one that helps the buyer think about their problem, with a specific observation about their company and a simple question.</li></ul>"
        )),
        ('inboxes-changed', 'What changed in the inbox', (
            "<p>The inbox is harder to reach because mailbox providers now enforce rules that used to be best practice, and because AI tools flooded it with generic email. A 2026 program has to be technically clean and genuinely selective, or its messages never get seen.</p>"
            "<p>Google's " + a(GOOGLE, 'email sender guidelines') + " ask senders to authenticate mail with SPF and DKIM, publish a DMARC record, make unsubscribing easy and keep the user-reported spam rate below 0.1%, never reaching 0.3%. Bulk senders face the strictest version of these rules, and Yahoo and Microsoft have moved in the same direction. When a domain crosses those lines, delivery suffers for everything it sends, including your normal business email if you send cold email from the main domain.</p>"
            "<p>The legal side has not gone away either. In the US, the " + a(FTC, 'FTC CAN-SPAM guide') + " requires accurate headers and subject lines, a physical address and a working opt out honored promptly, and it makes clear that a company cannot contract away its responsibility when someone else sends on its behalf. This is not legal advice; check the rules that apply to the markets you sell into.</p>"
            "<p>Meanwhile, the volume of cold email has grown. In late 2024, Docket founder Arjun Pillai told " + a(TECHCRUNCH, 'TechCrunch') + " that cold email reply rates had fallen by at least half over two years as AI tools made sending cheap. When sending is free, attention becomes the scarce resource.</p>"
            "<p>What a clean setup looks like in practice:</p>"
            "<ul><li>Secondary sending domains registered in your company's name, authenticated and warmed before use.</li>"
            "<li>A modest daily volume per inbox, increased slowly and only while spam complaints stay low.</li>"
            "<li>A list cleaned before sending, so bounces stay rare.</li>"
            "<li>Plain, short emails with a working opt out, and no attachments or heavy tracking in the first touch.</li>"
            "<li>Someone who watches the numbers every week and pauses a domain when it starts to slip.</li></ul>"
        )),
        ('channels', 'Which channels still work, and for what', (
            "<p>Email, phone and LinkedIn all still work in 2026, but each has a different job. Email reaches well-chosen accounts at a reasonable scale, phone creates fast conversations with people who pick up, and LinkedIn adds context and a human face to the outreach.</p>"
            + fig2 +
            "<p><b>Email</b> remains the backbone of most B2B outbound programs because it scales and gives the buyer time to think. It works when the account was chosen for a reason and the first two lines show that reason. Short beats long; one clear question beats a menu of options.</p>"
            "<p><b>Phone</b> is underused because it is uncomfortable, which is part of why it still works. " + a(GONG, "Gong's analysis of cold calls") + " found that reps who state their reason for calling have a 2.1 times higher success rate, that successful calls are nearly twice as long as unsuccessful ones, and that opening with \"did I catch you at a bad time\" makes a rep 40% less likely to book a meeting. In other words, the call works when it gets to the point and earns a real conversation.</p>"
            "<p><b>LinkedIn</b> works best as support, not as the main event. Viewing a profile, engaging with a post or sending a short note after an email makes the sender a real person. Automated connection requests followed by an immediate pitch are now so common that many buyers ignore them on sight.</p>"
            "<p><b>Signals</b> are not a channel, but they decide which channel to use and when. A new VP of Sales, a funding announcement, a cluster of open SDR roles or an office opening are all reasons to reach out this week rather than next quarter. The best programs choose the account and the reason first, then pick the channel that suits the person.</p>"
            "<p>A simple multichannel pattern for one account: an email that names the reason, a LinkedIn touch a few days later, a short call to the most likely owner, and one or two follow up emails that add something new each time. Four to six touches over two or three weeks is plenty when each one is relevant.</p>"
        )),
        ('motion', 'How an outbound motion runs week to week', (
            "<p>A working outbound motion repeats six steps every week: pick the target accounts, find a reason to contact each one now, research it, write a message built on that reason, have a person review it, and follow up on every reply. Most problems in outbound come from skipping one of the six.</p>"
            + fig3 +
            "<p><b>1. Target.</b> Start with a written ideal customer profile: industry, size, model, geography, and the problem you solve. Then build an account list that fits it. A smaller list you can work properly beats a large list you can only spray.</p>"
            "<p><b>2. Signal.</b> For each account, look for a reason to write now. If there is none, the account waits. This one rule removes a large share of the email that would otherwise be ignored.</p>"
            "<p><b>3. Research.</b> Confirm fit, find the person who owns the problem, and look at their recent news, open roles and public posts. Ten focused minutes on a good account is usually enough.</p>"
            "<p><b>4. Write.</b> Turn the research into one sentence about why you are writing now, connect it to one problem you solve, and end with a simple question. Write in the buyer's words, not your product's.</p>"
            "<p><b>5. Review.</b> A person reads the message before it is sent. They check the facts, the tone, whether the account still fits and whether the email would make sense to the buyer if they knew nothing about you. This is where most AI-written outbound fails, because the review step is the first thing cut when a team wants more volume.</p>"
            "<p><b>6. Follow up.</b> Every reply gets read and answered: interested replies quickly, objections thoughtfully, and opt outs immediately. Booked meetings get a short brief so the person taking the call knows why the conversation started.</p>"
            "<p>Then the loop closes. Once a week, look at what buyers replied, which signals produced conversations and which messages fell flat, and adjust the next week's targets and messaging. Outbound improves through this weekly review, not through more sending.</p>"
        )),
        ('ai-and-people', 'Where AI helps and where a person still decides', (
            "<p>AI is now good at the repetitive parts of outbound: finding accounts that match a profile, gathering research, drafting first versions of emails and sorting replies. A person still has to decide what is true, what is appropriate to send, what counts as a qualified meeting and when a campaign should stop.</p>"
            "<p>The first wave of fully autonomous AI SDRs promised to replace the whole function. Many teams found that unsupervised tools sent too much, got facts wrong and damaged both domains and reputations. The model that has settled in across the industry is hybrid: agents do the volume of the work, and people own the judgment.</p>"
            "<p>A practical split looks like this:</p>"
            "<ul><li><b>Agents:</b> build and refresh the account list, watch for signals, pull research together, draft the first email and follow ups, send at a safe pace, sort replies and prepare meeting briefs.</li>"
            "<li><b>People:</b> define the ideal customer and the qualified meeting, approve messaging, read every draft before it goes out, handle interested replies and sensitive conversations, and decide what to change each week.</li></ul>"
            "<p>This is how we run the Agent Base. Scout finds companies with a reason to buy now, Lens researches each account and Quill writes the first email and follow ups. A dedicated Agent Base manager reads every draft and edits or approves it; nothing reaches a buyer without that step. Relay sends approved emails at a safe pace, Echo reads and sorts every reply and drafts the answer, and Atlas writes a short brief for each booked meeting. The client can see the work on a live dashboard.</p>"
            "<p>Whatever tools you use, keep one rule: no message goes to a buyer that a person on your side has not read. Buyers already told Gartner they want reps who help them validate information. An email nobody checked cannot do that.</p>"
        )),
        ('measure', 'How to measure outbound in 2026', (
            "<p>Measure outbound by qualified meetings held and the pipeline they create, with positive reply rate as the leading indicator. Activity counts such as emails sent or dials made only tell you the program is running, not that it is working.</p>"
            "<p>A useful scorecard has five lines:</p>"
            "<ul><li><b>Deliverability health:</b> bounce rate, spam complaints and inbox placement, checked weekly. If these slip, nothing else matters.</li>"
            "<li><b>Positive reply rate:</b> replies that show interest or ask a real question, as a share of people contacted. This is the fastest signal that targeting and message are right.</li>"
            "<li><b>Meetings booked and held:</b> held matters more than booked. A meeting that no-shows did not happen.</li>"
            "<li><b>Qualified meetings:</b> meetings that meet the written definition you agreed on before launch: the right role, the right company, a real problem and a reason to keep talking.</li>"
            "<li><b>Pipeline and learning:</b> opportunities created, and what buyers said. Objections and reasons for no are some of the most valuable output of any outbound program.</li></ul>"
            "<p>Give a new program time. The first weeks go to setting up domains, testing messages and learning which segments respond. Judge the first month on quality and learning, and the following months on qualified meetings and pipeline.</p>"
            "<p>Finally, be careful with outside benchmarks. Reply and meeting rates vary widely by market, deal size and how narrow the list is, and many published figures come from vendors measuring their own customers. Your own trend line, week over week, is the number that matters.</p>"
        )),
    ],
    'conclusion': (
        "<p>Outbound sales in 2026 is not dead, and it is not the volume game it used to be. It works when it is precise, relevant and checked by a person. To recap:</p>"
        "<ol><li><b>Choose fewer accounts</b> and write to each one for a specific reason that applies now.</li>"
        "<li><b>Respect the buyer</b>: they research alone and avoid irrelevant outreach, but still value a rep who helps them decide.</li>"
        "<li><b>Respect the inbox</b>: authenticate, keep complaints low, make opting out easy, and never send cold email from your main domain.</li>"
        "<li><b>Use every channel for its job</b>: email for reach, phone for conversation, LinkedIn for context.</li>"
        "<li><b>Run the weekly loop</b> of target, signal, research, write, review and follow up.</li>"
        "<li><b>Let AI do the volume</b> and let a person own the judgment, with every message read before it is sent.</li>"
        "<li><b>Measure qualified meetings and learning</b>, not activity.</li></ol>"
        "<p>If you want to see how this looks with AI agents doing the research and drafting and a person approving every email, " + a(CAL, 'book a call about the Agent Base') + ".</p>"
    ),
    'faq': [
        ('What is outbound sales?',
         'Outbound sales is when your team contacts potential customers first, by email, phone or LinkedIn, instead of waiting for them to find you. It targets companies that fit your ideal customer profile and starts a conversation about a problem you can solve.'),
        ('Does outbound sales still work in 2026?',
         'Yes, but the version that works is more precise than before: a narrow target list, a specific reason to contact each account now, clean sending infrastructure and a person who reviews every message. High-volume, generic outbound mostly produces spam complaints and damaged domains.'),
        ('What is the difference between inbound and outbound sales?',
         'Inbound sales responds to buyers who come to you, for example through your website, content or referrals. Outbound sales chooses the buyer and reaches out first. Most B2B companies need both, because inbound depends on demand that already exists and outbound can create conversations in accounts you choose.'),
        ('Which outbound channel works best?',
         'No single channel works best for every buyer. Email is the backbone for reach, phone creates the fastest conversations, and LinkedIn adds context. Most effective programs combine them, choosing the account and the reason first and the channel second.'),
        ('Can AI run outbound sales on its own?',
         'Not well. AI agents are good at finding accounts, research, drafting and sorting replies, but unsupervised tools tend to send too much and get facts wrong. The approach that works in 2026 is hybrid: agents do the volume and a person approves what is sent and owns the judgment.'),
        ('What should I measure in an outbound program?',
         'Track deliverability health, positive reply rate, meetings held, qualified meetings that meet a written definition, and the pipeline they create. Emails sent and dials made only show activity, not results.'),
        ('How long does it take for outbound to work?',
         'Expect the first weeks to go to setup: domains, list building and testing messages. Judge the first month on message quality and what buyers say, then judge the following months on qualified meetings and pipeline. Programs improve through a weekly review of replies, not through more volume.'),
    ],
}
