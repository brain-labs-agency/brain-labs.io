# Spec for blog/ai-cold-calling-agents.html. Build: python3 tools/blogkit.py tools/posts/ai-cold-calling-agents.py
EXT = ' target="_blank" rel="noopener"'
CAL = 'https://cal.com/vero-grados-bl-agency/bl-meetings'


def a(href, text):
    return f'<a href="{href}"{EXT}>{text}</a>'


FCC = 'https://www.fcc.gov/document/fcc-makes-ai-generated-voices-robocalls-illegal'
ORRICK = 'https://www.orrick.com/insights/2024/02/Did-the-FCC-Really-Ban-AI-Generated-Voice-Calls-No-But-Restrictions-Apply'
GARTNER_CS = 'https://www.gartner.com/en/newsroom/press-releases/2024-07-09-gartner-survey-finds-64-percent-of-customers-would-prefer-that-companies-didnt-use-ai-for-customer-service'
GARTNER_AGENTIC = 'https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027'
INVOCA = 'https://www.invoca.com/blog/ai-in-customer-experience-what-buyers-told-us'
VALUESELLING = 'https://www.demandgenreport.com/?p=54360'
COGNISM = 'https://www.cognism.com/cold-calling-report-2025'
GONG = 'https://www.gong.io/blog/cold-call-stats'

INV_LINK = a(INVOCA, "Invoca's 2026 buyer research")

fig1 = figure(1, bar_chart('What consumers say AI handles worst on a call', [
    ('Context and nuance', 43),
    ('Solving complex issues', 42),
    ('Empathy', 36),
], unit='%', vmax=60, highlight=('Context and nuance',)),
    f'Share of US consumers naming each area as what AI is worst at, from {INV_LINK} (about 700 consumers who recently made a high-stakes purchase). Invoca sells AI voice agents, so these are a vendor\'s figures, and the sample is consumers, not B2B buyers. The pattern still matches what sales teams report on cold calls.')

fig2 = figure(2, table(['Part of the call', 'AI agent today', 'Person on the phone'], [
    ['<b>Research before dialing</b>', 'Strong. Pulls company news, role, tools and signals in seconds.', 'Slow by hand, so it often gets skipped.'],
    ['<b>Dialing and voicemail</b>', 'Strong for volume, but subject to the same consent rules as any artificial voice.', 'Limited by hours in the day.'],
    ['<b>Opening the call</b>', 'Can state a reason, but buyers often hang up once they hear a bot.', 'A clear reason for the call, said by a human, earns the next 30 seconds.'],
    ['<b>Objections and nuance</b>', 'Weak. Scripts break when the buyer goes off path.', 'Strong when the rep is trained and listens.'],
    ['<b>Booking and notes</b>', 'Strong. Logs the call, books the slot, writes the summary.', 'Often late or incomplete.'],
    ['<b>Judgement on fit</b>', 'Needs clear rules and a person reviewing.', 'Decides, and owns the result.'],
]), 'Where AI cold calling agents help and where a person still decides. The pattern: AI is strongest before and after the conversation, people are strongest during it.')

fig3 = figure(3, bar_chart('How customers feel about companies using AI in service', [
    ('Would prefer companies not use AI', 64),
    ('Would consider switching to a competitor', 53),
], unit='%', vmax=100, highlight=('Would prefer companies not use AI',)),
    f'From a {a(GARTNER_CS, "Gartner survey of 5,728 customers")} run in December 2023 and published in July 2024. The survey is about customer service, not cold calls, but it shows how many people resist talking to AI when they expected a person. The top worry was that AI makes it harder to reach a human.')

POST = {
    'slug': 'ai-cold-calling-agents',
    'title': 'AI cold calling agents: what they can and can\'t do',
    'h1': 'AI cold calling agents: what they <em>can</em> and can\'t do',
    'description': 'What AI cold calling agents actually do well in B2B outbound, where they fall short, the FCC rules on AI voices, how buyers react, and how to combine agents with people on the phone.',
    'category': 'AI in sales',
    'date': '2026-12-03',
    'date_label': 'December 3, 2026',
    'hero_img': 'cover-ai-cold-calling-agents',
    'card_img': 'cover-ai-cold-calling-agents',
    'card_title': 'AI cold calling agents: what they can and can\'t do',
    'card_text': 'Where AI voice agents help, where they break, and the rules that apply before you dial.',
    'takeaways': [
        'AI cold calling agents are strong before and after the conversation: research, dialing, logging, booking and follow-up. They are weakest in the middle, when a real buyer pushes back.',
        'In the US, the FCC ruled in 2024 that AI-generated voices count as "artificial" under the TCPA, so the consent and disclosure rules for prerecorded calls apply to them.',
        'Many people resist talking to AI when they expected a person: in a Gartner survey, 64% of customers said they would prefer companies did not use AI in service.',
        'The setup that works for most B2B teams is hybrid: agents prepare every call and handle the admin, and a trained person has the conversation.',
    ],
    'intro': (
        '<p>AI voice agents can now hold a phone conversation that sounds close to human. So founders and sales leaders are asking a fair question: can an AI agent do our cold calling? The short version is that it can do a lot of the work around a cold call, and much less of the call itself.</p>'
        '<p>This guide explains what AI cold calling agents are, what they do well, where they break in B2B outbound, the US rules that apply to AI voices, how buyers react, and how to set up a team where agents and people each do the part they are good at. Each section opens with the direct answer. Nothing here is legal advice; check the rules with your own counsel before you dial.</p>'
    ),
    'cta': {
        'inline_lead': 'Want agents doing the prep while people do the talking?',
        'inline_text': 'Book a 30 minute call to see the Agent Base: AI agents research every account and prepare every meeting, and a dedicated Agent Base manager approves what goes out.',
        'href': CAL,
        'target': EXT,
        'button': 'Book a call',
        'band_label': 'The Agent Base',
        'band_h2': 'Agents prepare. <em>People</em> decide.',
        'band_text': 'Scout finds accounts with a reason to talk, Lens researches them and Atlas briefs every booked meeting. Your dedicated Agent Base manager approves every message, and you see it all on a live dashboard.',
    },
    'sections': [
        ('what-they-are', 'What an AI cold calling agent is', (
            '<p>An AI cold calling agent is software that places outbound phone calls and talks to the person who answers, using a synthetic voice, speech recognition and a language model that decides what to say next. Unlike an old robocall, it does not play one fixed recording; it responds to what it hears.</p>'
            '<p>The label covers several kinds of tools, and it helps to separate them before you compare vendors:</p>'
            '<ul><li><b>Full voice agents.</b> The AI dials, speaks, handles replies and tries to book a meeting with no person on the line.</li>'
            '<li><b>Dialer assistants.</b> A person makes the call, and AI handles the dialing, skips voicemails and busy signals, and connects the rep only when someone answers.</li>'
            '<li><b>Live coaching tools.</b> AI listens to a human call and suggests answers, questions or next steps on screen.</li>'
            '<li><b>Pre-call and post-call agents.</b> AI researches the account before the call, then writes notes, updates the CRM and drafts the follow-up email after it.</li></ul>'
            '<p>Most of the hype is about the first kind. Most of the proven value today is in the other three. When a vendor says "AI SDR that calls", ask which of these it is, because the risks and the results are very different.</p>'
            '<p>Gartner expects ' + a(GARTNER_AGENTIC, 'over 40% of agentic AI projects to be canceled by the end of 2027') + '. Avoid joining them by starting with the job: which part of your calling process is slow or skipped today?</p>'
        )),
        ('what-they-do-well', 'What AI calling agents do well', (
            '<p>AI agents are good at the repeatable work that surrounds a cold call: preparing, dialing, logging and following up. These are the parts reps skip or rush, so automating them often improves results more than replacing the rep would.</p>'
            '<p><b>Research before the dial.</b> A good call starts with a reason to call. An agent can read the company\'s recent news, open roles, tools and the prospect\'s role in seconds and hand the rep a short brief.</p>'
            '<p><b>Dialing and connection.</b> Most dials do not reach a person. AI dialers can work through a list, skip dead numbers and voicemails, and only bring in a rep when someone picks up. That gives the rep more conversations per hour without changing who has them.</p>'
            '<p><b>Persistence.</b> Many conversations come from the second, third or fourth attempt. The ' + a(COGNISM, 'Cognism State of Cold Calling 2025') + ' found teams had reached 93% of their eventual conversations by the third call. Agents do not forget to call back, and they keep the cadence steady across hundreds of accounts.</p>'
            '<p><b>Notes, CRM and follow-up.</b> After the call, an agent can transcribe it, summarize it, update the record and draft the follow-up email for a person to check. This is the work that most often falls through the cracks on a busy day.</p>'
            '<p><b>Simple, expected calls.</b> Confirming a meeting, rescheduling, reminding someone of a webinar they signed up for, or qualifying an inbound lead who asked to be called are all short, predictable conversations. A voice agent can handle many of these well, as long as it identifies itself and the person consented to the call.</p>'
        )),
        ('where-they-fall-short', 'Where AI agents fall short on B2B cold calls', (
            '<p>AI agents struggle most in exactly the part of a cold call that decides the outcome: the first 30 seconds with a busy stranger, and the objections that follow. A cold call is unscripted by nature, and B2B buyers go off script quickly.</p>'
            + fig1 +
            '<p>Three weak spots show up again and again:</p>'
            '<ul><li><b>Context and nuance.</b> The buyer says "we just signed with someone else, but talk to me in Q2" or "I\'m not the person, but my colleague in ops might be". A trained rep hears the opening. An agent often hears a rejection, or pushes on when it should stop.</li>'
            '<li><b>Stale or wrong data.</b> If the agent opens with the wrong tool, title or company detail, the call is over. Explorium, which sells account data, argued in a ' + a('https://www.explorium.ai/blog/data-for-gtm/why-ai-voice-agents-fail-at-b2b-cold-calling-2026-for-sdr-teams/', '2026 piece on why voice agents fail') + ' that this is "a data problem, not a voice-synthesis problem". People recover from a wrong detail; scripts usually do not.</li>'
            '<li><b>Trust in the first seconds.</b> Cold calls work when the caller states a clear reason. In Gong\'s ' + a(GONG, 'analysis of cold calls') + ', stating the reason for the call raised success 2.1 times. The reason lands differently when the buyer realizes a bot is saying it.</li></ul>'
            '<p>Sales leaders still rate the human call highly. A 2026 ' + a(VALUESELLING, 'ValueSelling study') + ' found salespeople rate every human-led prospecting tactic above every automated one, with cold calling second only to client referrals. The same study found 46% say reps give up too easily on the phone, which is a coaching problem an agent can support but not fix on its own.</p>'
            '<p>The practical rule: the more complex your sale and the smaller your market, the less you should let an agent speak for you to a cold prospect.</p>'
        )),
        ('rules', 'The rules: what the FCC says about AI voices', (
            '<p>In the US, AI-generated voices are treated as "artificial" voices under the Telephone Consumer Protection Act, so the same consent and disclosure rules that apply to prerecorded calls apply to them. The FCC confirmed this in a ' + a(FCC, 'unanimous declaratory ruling in February 2024') + '.</p>'
            '<p>The ruling did not ban AI voice calls. As the law firm Orrick ' + a(ORRICK, 'explained at the time') + ', it confirms that AI voices, including cloned voices, fall under the existing TCPA restrictions. In Orrick\'s summary:</p>'
            '<ul><li><b>Marketing calls</b> with an artificial voice to residential or mobile numbers need the person\'s prior express <b>written</b> consent.</li>'
            '<li><b>Non-marketing calls</b> to mobile numbers need prior express consent.</li>'
            '<li><b>Identification</b> is required: the call must clearly state who is calling and give a phone number.</li>'
            '<li><b>Opt-out</b> is required for marketing calls: an automated way for the person to ask not to be called again.</li></ul>'
            '<p>For B2B teams, the trap is mobile numbers. Many direct dials for decision-makers are mobile phones, and the rules above apply to those calls even when you are selling to a business. Calls made by a person in real time are treated differently from calls made with an artificial voice, which is one more reason many teams keep a human on cold calls and use AI around them.</p>'
            '<p>States add their own telemarketing and do-not-call rules. Before any voice agent calls a cold list, have counsel review which numbers are mobile, what consent you hold and how the agent identifies itself. An agent can make many non-compliant calls very quickly.</p>'
            '<p>The safest uses of AI voice today are calls the other person expects: an inbound lead who asked for a call back, a confirmation of a meeting they booked, or a reminder for something they signed up for.</p>'
        )),
        ('buyers', 'How buyers react to AI on the phone', (
            '<p>Many people still resist talking to AI when they expected a human, and most want to be told when they are. That is the biggest commercial risk of AI cold calls, separate from the legal one.</p>'
            + fig3 +
            '<p>Gartner found that 64% of customers would prefer companies did not use AI in customer service, and 53% would consider switching to a competitor if they learned a company would. The top concern was that AI would make it harder to reach a person. A cold call starts with even less goodwill than a service call, because the buyer did not ask for it.</p>'
            '<p>Disclosure matters too. In ' + a(INVOCA, 'Invoca\'s 2026 research') + ', 83% of consumers said it matters that a brand\'s AI clearly identifies itself as AI, and 96% said human connection is important in a high-stakes purchase. When AI fails, 38% blamed the brand alone, not the technology. Your prospect will remember your company name, not the vendor\'s.</p>'
            '<p>Some vendors point out that many people cannot tell they are speaking to AI. Invoca found 63% either never realized it or were not sure. That is not a reason to hide it. In B2B, buyers talk to each other, and a prospect who finds out later that a "rep" was a bot is unlikely to trust the next email from you.</p>'
            '<p><b>What this means in practice.</b> If you test AI voice on outbound, have it say up front that it is an AI assistant calling for your company, keep the call short, offer a person and make opting out easy. Measure not just meetings booked, but complaints, hang-ups in the first seconds, and how many booked meetings your closers accept.</p>'
        )),
        ('hybrid', 'The setup that works: agents prepare, people talk', (
            '<p>For most B2B teams, the best use of AI in cold calling is hybrid: agents research, dial, log and follow up, and a trained person has the live conversation. This keeps the scale and consistency of software and the judgement of a human where it counts.</p>'
            + fig2 +
            '<p>A simple way to set it up:</p>'
            '<ol><li><b>Agent research.</b> Before each call block, an agent prepares a short brief for every account: why now, who to ask for, and one specific opener.</li>'
            '<li><b>Assisted dialing.</b> The rep works the list with a dialer that skips dead ends and logs every attempt.</li>'
            '<li><b>Human conversation.</b> The rep states the reason for the call, listens and handles objections.</li>'
            '<li><b>Agent follow-through.</b> After the call, an agent writes the summary, updates the CRM and drafts the follow-up for the rep to approve.</li>'
            '<li><b>Meeting brief.</b> When a meeting is booked, an agent writes a brief for the closer so the first meeting starts where the call left off.</li></ol>'
            '<p>This is how we think about the Agent Base. It runs LinkedIn, email and calls on verified direct dials, with each agent doing one job. <b>Scout</b> finds accounts with a reason to talk now, <b>Lens</b> researches each one, <b>Quill</b> drafts the emails, <b>Relay</b> sends at a safe pace, <b>Echo</b> sorts replies and <b>Atlas</b> writes a brief for every booked meeting. A dedicated Agent Base manager approves every email before it reaches a buyer, so nothing goes out on autopilot.</p>'
            '<p>If calling is the heart of your motion and you want your own reps on the phone, our ' + '<a href="/talent">talent team</a>' + ' places bilingual SDRs from Latin America who are interviewed in English with a live cold call roleplay. For more on the wider trade-off, see ' + '<a href="/blog/ai-sdr-vs-human-sdr">AI SDR vs human SDR</a>' + '.</p>'
        )),
        ('evaluate', 'How to evaluate an AI cold calling tool', (
            '<p>Judge an AI calling tool on how it handles consent, disclosure, bad data and the hand-off to a person, not on how natural the demo voice sounds. Every demo sounds good; the question is what happens on call 300 with a buyer who is busy and annoyed.</p>'
            '<p>Questions to ask before you sign:</p>'
            '<ul><li><b>Which job does it do?</b> Full voice agent, dialer assistant, live coaching or pre and post call work? Get it in writing.</li>'
            '<li><b>How does it handle consent?</b> Does it check whether numbers are mobile, respect do-not-call lists and keep a record of consent?</li>'
            '<li><b>How does it identify itself?</b> Can you set it to say it is an AI assistant at the start of every call, with your company name and a number?</li>'
            '<li><b>What happens off script?</b> Ask for unedited recordings of calls where the buyer objected, asked something unexpected or was rude.</li>'
            '<li><b>When does a person take over?</b> Can it hand a live call to a rep, and how fast?</li>'
            '<li><b>Where does its data come from?</b> How fresh is it, and what happens when a detail is wrong?</li>'
            '<li><b>Who reviews the output?</b> Can a person check summaries, follow-up emails and booked meetings before they count?</li></ul>'
            '<p>Then run a small, controlled test. Pick one segment, one use case and a fixed period. Compare meetings held, meetings your closers accept, complaints and opt-outs against your human baseline. If you are weighing outside help more broadly, our list of ' + '<a href="/blog/questions-to-ask-outsourced-sdr-agency">questions to ask an outsourced SDR agency</a>' + ' covers the same ground for providers.</p>'
        )),
    ],
    'conclusion': (
        '<p>AI cold calling agents are useful, but not in the way most headlines suggest. They are best at the work around a call and at calls people expect, and weakest at the cold conversation itself. Here is the short version:</p>'
        '<ol><li><b>Know which tool you are buying:</b> full voice agent, dialer assistant, live coaching or pre and post call work.</li>'
        '<li><b>Use agents for the repeatable parts:</b> research, dialing, persistence, notes, follow-up and meeting briefs.</li>'
        '<li><b>Keep people on cold conversations,</b> especially in complex sales and small markets where every account counts.</li>'
        '<li><b>Treat AI voices as artificial voices under the TCPA:</b> consent, identification and opt-out, checked by counsel.</li>'
        '<li><b>Disclose, measure and review:</b> say it is AI, track complaints and accepted meetings, and have a person check the output.</li></ol>'
        '<p>If you want to see how agents and a dedicated Agent Base manager would work on your market, <a href="' + CAL + '"' + EXT + '>book a call</a>.</p>'
    ),
    'faq': [
        ('Can AI do cold calling?',
         'AI voice agents can dial and hold simple conversations, but they struggle with objections, nuance and trust on true cold calls to busy B2B buyers. Most teams get better results using AI to research, dial, log and follow up while a person has the conversation.'),
        ('Are AI cold calls legal in the US?',
         'They are not banned, but in February 2024 the FCC ruled that AI-generated voices count as artificial voices under the TCPA. Marketing calls with an artificial voice to residential or mobile numbers need prior express written consent, and the call must identify the caller and offer an opt-out. Check with counsel before you dial.'),
        ('Do the TCPA rules apply to B2B calls?',
         'They can. Many decision-makers\' direct dials are mobile numbers, and the artificial voice rules for mobile numbers apply even when you are selling to a business. State laws can add further requirements.'),
        ('Should an AI calling agent say it is AI?',
         'Yes. The rules require the call to identify who is calling, and buyers expect honesty: in Invoca\'s 2026 research, 83% of consumers said it matters that AI identifies itself. Hiding it risks trust with the accounts you most want.'),
        ('What is the best use of AI in cold calling?',
         'Preparing each call with account research, dialing efficiently, calling back consistently, writing notes and follow-ups, and briefing the closer on booked meetings. These are the tasks reps skip most often.'),
        ('Will AI voice agents replace SDRs?',
         'Not for complex B2B cold calling today. They can take over much of the admin and some expected calls, which frees SDRs to spend more time in real conversations. Teams that combine both tend to get the most from each.'),
        ('How should I test an AI calling tool?',
         'Run a short, controlled test on one segment and one use case. Compare meetings held, meetings your closers accept, complaints and opt-outs with your human baseline, and listen to unedited recordings of difficult calls.'),
    ],
}
