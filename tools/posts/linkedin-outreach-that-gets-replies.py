# Spec for blog/linkedin-outreach-that-gets-replies.html. Build: python3 tools/blogkit.py tools/posts/linkedin-outreach-that-gets-replies.py
EXT = ' target="_blank" rel="noopener"'
CAL = 'https://cal.com/vero-grados-bl-agency/bl-meetings'


def a(href, text):
    return f'<a href="{href}"{EXT}>{text}</a>'


BELKINS = 'https://belkins.io/blog/linkedin-outreach-study'
EXPANDI = 'https://expandi.io/state-of-linkedin-outreach-h2-2026/'
HUBLEAD = 'https://www.hublead.io/linkedin-invitation-limit'

fig1 = figure(1, table(['Connection request', 'Accepted', 'Replied'], [
    ['<b>With a personalized note</b>', '25.3%', '<b>8.2%</b>'],
    ['<b>Without a note</b>', '27.6%', '5.3%'],
]), f'A note costs a little acceptance and buys a lot of replies. Based on 11.5 million connection requests sent in 2025. Source: {a(BELKINS, "Belkins, LinkedIn B2B outreach study, 2026")}, using Expandi data.')

fig2 = figure(2, bar_chart('Reply rate by number of messages in a LinkedIn sequence', [
    ('1 message', 6.3),
    ('2 messages', 6.8),
    ('3 messages', 9.8),
    ('4 messages', 7.9),
    ('5 or more messages', 5.0),
], unit='%', highlight=('3 messages',)),
    f'Three messages is the sweet spot; five or more performs worse than sending one. Based on more than 6.7 million outbound messages, May 2025 to April 2026. Source: {a(EXPANDI, "Expandi, The State of LinkedIn Outreach, H2 2026")}.')

fig3 = figure(3, steps('A LinkedIn sequence that earns a reply', [
    ('Warm up', 'Profile, posts, a view'),
    ('Request', 'Short note, one reason'),
    ('Message 1', 'The point, no pitch'),
    ('Message 2', 'Something useful'),
    ('Message 3', 'Easy yes or no'),
], accent=('Message 2',)),
    'Five steps over two to three weeks. The second message (amber) is where most replies start, because it gives the buyer something before it asks for anything.')

POST = {
    'slug': 'linkedin-outreach-that-gets-replies',
    'title': 'LinkedIn outreach that gets replies: what the 2026 data says',
    'h1': 'LinkedIn outreach that gets <em>replies</em>',
    'description': 'How to write LinkedIn outreach that B2B buyers answer: profile, connection notes, message length, how many follow ups, timing, AI versus human writing and the limits that keep your account safe, with 2026 benchmark data.',
    'category': 'Outbound',
    'date': '2026-12-09',
    'date_label': 'December 9, 2026',
    'hero_img': 'cover-linkedin-outreach-that-gets-replies',
    'card_img': 'cover-linkedin-outreach-that-gets-replies',
    'card_title': 'LinkedIn outreach that gets replies',
    'card_text': 'What millions of 2025 and 2026 LinkedIn messages show about notes, follow ups, length, timing and AI writing.',
    'takeaways': [
        'Most LinkedIn outreach fails before the first message: a weak profile, a generic request and a pitch on accept. Buyers answer people who look credible and give a clear reason to talk.',
        'A short personalized note lowers acceptance slightly but raises replies. In 2025 data from Belkins and Expandi, requests with a note got an 8.2% reply rate versus 5.3% without.',
        'Three messages is the sweet spot. Expandi found sequences of three messages replied at 9.8%, while five or more did worse than a single message.',
        'Send slowly and stay human. LinkedIn restricts accounts that send many invitations in a short time and bans automation tools, so volume tricks put your profile at risk.',
    ],
    'intro': (
        "<p>LinkedIn outreach gets replies when three things line up: the right person, a profile that earns trust in five seconds, and a short message with one clear reason to talk. Most outreach misses at least one of them, which is why so many inboxes are full of connection requests followed by an instant pitch that nobody answers.</p>"
        "<p>This guide uses two large 2026 data sets, " + a(BELKINS, "Belkins' LinkedIn outreach study") + " and " + a(EXPANDI, "Expandi's State of LinkedIn Outreach report") + ", to show what actually moves acceptance and reply rates for B2B outreach: notes, length, follow ups, timing and AI writing. Both companies sell outbound services or software, so we treat their numbers as strong signals rather than laws. Each section opens with the direct answer.</p>"
    ),
    'cta': {
        'inline_lead': 'Want LinkedIn, email and calls working together?',
        'inline_text': 'Book a 30 minute call to see the Agent Base: AI agents research each account and draft the outreach, and a dedicated Agent Base manager approves every message before it reaches a buyer.',
        'href': CAL,
        'target': EXT,
        'button': 'Book a call',
        'band_label': 'The Agent Base',
        'band_h2': 'Outreach that sounds like a <em>person</em>, because a person checks it.',
        'band_text': 'Scout finds accounts with a reason to talk, Lens researches them and Quill drafts the message. Your dedicated Agent Base manager approves every word, Relay sends at a safe pace, Echo sorts every reply and Atlas briefs you before each meeting.',
    },
    'sections': [
        ('benchmarks', 'What a good LinkedIn reply rate looks like in 2026', (
            "<p>A typical B2B LinkedIn campaign today gets around a quarter of its connection requests accepted, and somewhere between 7% and 10% of its messages answered. If your numbers are well below that, the problem is usually targeting or the message, not the channel.</p>"
            "<p>The two biggest recent data sets point in the same direction:</p>"
            "<ul><li><b>Expandi</b> analyzed more than 13 million connection requests and 6.7 million messages from May 2025 to April 2026. It found " + a(EXPANDI, '28.5% of requests accepted and 10.4% of messages answered') + " across the platform.</li>"
            "<li><b>Belkins</b> studied 14,077 contacts from 34 of its own client projects in 2025. In that sample, " + a(BELKINS, '18.7% of invited prospects accepted the connection request') + ", the overall reply rate was 7.2%, and 1.3% of connected prospects booked a meeting.</li></ul>"
            "<p>Two details matter more than the averages. First, the spread is wide. Belkins saw reply rates from 4.2% to 10.5% depending on industry, and US prospects replied at 6.0%. Expandi saw acceptance range from 17.5% in some industries to over 40% in others. A single benchmark tells you little about your market.</p>"
            "<p>Second, the channel is getting harder. Expandi found that replies to the note inside a connection request " + a(EXPANDI, 'fell from 3.5% in May 2025 to 2.2% in April 2026') + ". Buyers receive more automated requests than ever, and they have learned to ignore the ones that read like a template.</p>"
            "<p>So use benchmarks as a smoke alarm, not a target. If fewer than one in five people accept your requests, look at your list and profile. If people accept but fewer than one in twenty reply, look at your messages. The rest of this guide covers both.</p>"
        )),
        ('profile', 'Fix your profile before you send anything', (
            "<p>Your profile is the landing page for every request you send, so fix it first. A buyer who gets your invitation looks at your photo, headline and last few posts, and decides in seconds whether you are a peer worth knowing or a seller worth ignoring.</p>"
            "<p>A profile that earns acceptance has four things:</p>"
            "<ul><li><b>A clear photo and a plain headline.</b> Say who you help and with what, in words your buyer uses. \"Helping US staffing firms fill hard roles faster\" beats a list of buzzwords.</li>"
            "<li><b>An About section written for the buyer.</b> Two or three short paragraphs about the problems you solve, not a CV.</li>"
            "<li><b>Recent activity.</b> A few posts or thoughtful comments in the last month show there is a real person behind the account.</li>"
            "<li><b>Consistency with your email.</b> If you also email the same buyer, the name, title and company should match exactly.</li></ul>"
            "<p>Activity has a measurable effect. In Expandi's data, 38 accounts that had more than 1,000 followers and posted consistently " + a(EXPANDI, 'saw 30.5% acceptance against a platform average of 27% to 29%') + ". Expandi calls that sample small and directional, and we agree, but it matches what most sellers see: people accept requests from someone whose name they have already seen in their feed.</p>"
            "<p>Warming up helps for the same reason. Before you send a request, follow the person, read what they post and leave a useful comment when you have something to add. Do not fake it. A generic \"Great post!\" is as easy to spot as a generic pitch. When your request arrives a few days later, you are no longer a stranger.</p>"
            "<p>Last, think about who sends. A founder or senior leader usually gets more acceptance from senior buyers than a junior rep. If a rep sends, the profile should still look like an expert in the buyer's problem, not a seller hitting a quota.</p>"
        )),
        ('connection-note', 'Should you add a note to your connection request?', (
            "<p>Yes, if the note is short and specific. A note slightly lowers how many people accept, but it raises how many reply, and replies are what you want. Without a note, more people click accept and then ignore your first message.</p>"
            + fig1 +
            "<p>Belkins describes the note as " + a(BELKINS, '\"a soft filter\"') + ": it puts off people who were never going to talk, and it gives the right people a reason to answer. A good note does three things in one or two sentences:</p>"
            "<ul><li><b>Shows why them.</b> A specific trigger: their new role, a post they wrote, a hiring push, an expansion into a new state.</li>"
            "<li><b>Shows why you.</b> What you have in common or why your work is relevant, in a few words.</li>"
            "<li><b>Asks for nothing big.</b> The goal of the note is acceptance. Save the meeting request for later.</li></ul>"
            "<p>Here is the difference in practice:</p>"
            "<ul><li><b>Weak:</b> \"Hi Dana, I'd love to connect and share how we help companies like yours grow revenue.\"</li>"
            "<li><b>Better:</b> \"Hi Dana, saw your post on hiring traveling nurses in Texas. We work with staffing teams on the same problem. Happy to connect.\"</li></ul>"
            "<p>Friendly, familiar openers also help. In Expandi's analysis of single request campaigns, an opener that referenced a shared group " + a(EXPANDI, 'was accepted 63.6% of the time') + ", more than double the baseline. You cannot fake a shared group, but you can lead with whatever real connection exists: an event, a community, a mutual contact or a post.</p>"
            "<p>One warning: notes are not the place to pitch. If the note already asks for a call, the buyer has nothing to gain by accepting.</p>"
        )),
        ('first-message', 'What to write in the first message after they accept', (
            "<p>Write a short message that explains why you reached out and gives the buyer something to react to, without a calendar link. The first message after acceptance is a conversation opener, not a sales page, and the buyer should be able to answer it in one line.</p>"
            "<p>Length matters, but not in a simple way. In Expandi's single message campaigns, messages of " + a(EXPANDI, '151 to 200 characters replied at 8.5%') + ", above the 6.8% baseline, while very long messages over 500 characters replied at 5.8%. That is about two or three short sentences. Expandi also saw very high reply rates for ultra short messages, but on only nine campaigns, so we would not build a strategy on it.</p>"
            "<p>A first message that works usually follows this shape:</p>"
            "<ol><li><b>One line of context.</b> Why you are writing to this person now. Reuse the trigger from your note or add a second one.</li>"
            "<li><b>One line of relevance.</b> A problem you see often in companies like theirs, stated as an observation, not a claim.</li>"
            "<li><b>One easy question.</b> Something they can answer without a meeting: \"Is that on your plate this quarter, or handled?\"</li></ol>"
            "<p>What to leave out:</p>"
            "<ul><li><b>The pitch deck in text form.</b> Features, awards and client logos belong later, if at all.</li>"
            "<li><b>A calendar link in message one.</b> It asks for thirty minutes before you have earned thirty seconds.</li>"
            "<li><b>Fake familiarity.</b> \"Hope you're crushing it\" or a compliment that could fit anyone.</li>"
            "<li><b>Attachments and long links.</b> They look like marketing and slow the reply.</li></ul>"
            "<p>If you want to compare formats, test them against each other with the same audience. Belkins found that " + a(BELKINS, 'Messenger campaigns, which message existing connections, replied at 12.2%') + ", higher than cold connection campaigns at 7.9% and InMail at 7.5%. Your existing network, and people who already engaged with you, usually deserve the first message.</p>"
        )),
        ('follow-ups', 'How many follow ups to send, and when', (
            "<p>Send up to three messages in total, a few days apart, then stop. Three is where LinkedIn reply rates peak; after that, each extra message adds annoyance faster than it adds replies.</p>"
            + fig2 +
            "<p>Expandi's numbers are clear: sequences of " + a(EXPANDI, 'three messages replied at 9.8%') + ", and sequences of five or more replied at 5.0%, which Expandi notes is worse than sending a single message. The second message is often the one that works; in the same data it " + a(EXPANDI, 'converted at 8.8% per send') + ".</p>"
            + fig3 +
            "<p>Each follow up needs a new reason to exist. \"Just bumping this\" adds nothing. Better options:</p>"
            "<ul><li><b>Message two: give something.</b> A short insight, a relevant article from a source they trust, a question you heard from a peer of theirs. No ask.</li>"
            "<li><b>Message three: make it easy to close.</b> A plain yes or no question, or permission to stop: \"Not a priority right now? Happy to leave it there.\"</li></ul>"
            "<p>On timing, the data says it matters less than people think. Expandi saw requests sent in the morning " + a(EXPANDI, 'accepted at roughly 32% versus about 24% in the evening') + ", but reply rates stayed flat across the day. Belkins found the gap between the best and worst weekday was " + a(BELKINS, 'less than one percentage point') + ". Send requests in your buyer's morning, and spend the rest of your energy on the message.</p>"
            "<p>Finally, connect LinkedIn with your other channels. A buyer who ignores a LinkedIn message may answer a short email that mentions it, or pick up a call. One message per channel per week is plenty.</p>"
        )),
        ('ai-and-limits', 'AI writing, automation tools and the limits that protect your account', (
            "<p>Use AI to research and draft, but have a person review and send. Human written LinkedIn messages still earn more acceptance than AI written ones, and automation tools that send for you break LinkedIn's rules and put your account at risk.</p>"
            "<p>On writing quality, the honest answer is that AI does not hurt replies much but does not help much either. Expandi compared 118 campaigns and found " + a(EXPANDI, 'human written messages outperformed AI generated ones on acceptance by about 12%') + ", while reply rates were effectively identical. Belkins saw a similar picture: " + a(BELKINS, 'a 7.3% reply rate with AI prompts versus 7.0% without') + ". AI saves time on research and first drafts. A person still decides what is true, relevant and worth sending.</p>"
            "<p>The bigger risk is account safety. Points to know:</p>"
            "<ul><li><b>Invitation limits are real but unpublished.</b> Many sellers observe a ceiling of about 100 invitations a week, but as Hublead notes, " + a(HUBLEAD, '\"LinkedIn does not publish the number\"') + ".</li>"
            "<li><b>Restrictions follow bursts.</b> Hublead quotes LinkedIn Help saying accounts can be restricted when they " + a(HUBLEAD, '\"send many invitations within a short amount of time\"') + ", and that " + a(HUBLEAD, 'all members, Basic and Premium, are subject to invitation limits') + ".</li>"
            "<li><b>Automation tools are against the rules.</b> LinkedIn's help center lists " + a('https://www.linkedin.com/help/linkedin/answer/a1341387', 'prohibited software and extensions') + ": its User Agreement bans bots and third party tools that scrape or automate activity on the site, and accounts that use them can be restricted. Many \"safe\" automation tools are still third party software acting on your account.</li>"
            "<li><b>Pending invitations pile up.</b> Withdraw old requests that never got accepted, and keep your list tight so fewer people ignore you.</li></ul>"
            "<p>The safest pattern is also the one that gets replies: fewer, better requests to people with a clear reason to talk, sent at a human pace by a person who read them first.</p>"
        )),
        ('agent-base', 'Where the Agent Base fits', (
            "<p>The Agent Base runs outbound for US B2B companies across LinkedIn, email and calls, with AI agents doing the research and drafting and a dedicated Agent Base manager approving every message before a buyer sees it. It starts where each buyer can actually be reached, rather than forcing every account through one channel.</p>"
            "<p>Applied to LinkedIn, the work in this guide maps to the agents like this:</p>"
            "<ul><li><b>Scout</b> finds accounts with a real reason to talk now, and the person who decides, so requests go to fewer, better prospects.</li>"
            "<li><b>Lens</b> researches each account and person, which gives every note and message a specific trigger instead of a template.</li>"
            "<li><b>Quill</b> drafts the note, the first message and the follow ups in the short format the data rewards.</li>"
            "<li><b>Your dedicated Agent Base manager</b> reads and approves every message. Nothing reaches a buyer without this human step.</li>"
            "<li><b>Relay</b> sends at a safe, human pace, <b>Echo</b> sorts every reply and hands interested buyers to the manager, and <b>Atlas</b> writes a short brief before each meeting.</li></ul>"
            "<p>What it does not do is blast connection requests through an automation tool. If your best buyers are rarely active on LinkedIn, we will say so, and lean on email and calls instead.</p>"
        )),
    ],
    'conclusion': (
        "<p>LinkedIn still works for B2B outreach, but it rewards the opposite of volume: a credible profile, a short note with a real reason, two or three messages that give before they ask, and a human pace. To recap:</p>"
        "<ol><li><b>Benchmarks</b> sit around a quarter of requests accepted and 7% to 10% of messages answered, with wide swings by industry. Use them to find the weak step.</li>"
        "<li><b>Your profile</b> is the landing page. A clear headline and recent activity raise acceptance.</li>"
        "<li><b>Add a note.</b> It trims acceptance a little and lifts replies a lot.</li>"
        "<li><b>Keep the first message</b> to two or three sentences with one easy question and no calendar link.</li>"
        "<li><b>Stop at three messages,</b> each with a new reason, and send requests in the buyer's morning.</li>"
        "<li><b>Let AI draft, let a person send.</b> Human review keeps quality up, and skipping automation tools keeps your account safe.</li></ol>"
        "<p>If you want LinkedIn, email and calls run for you with a person approving every message, " + a(CAL, 'book a call about the Agent Base') + ".</p>"
    ),
    'faq': [
        ('What is a good reply rate for LinkedIn outreach?',
         'In large 2025 and 2026 data sets, around a quarter of connection requests get accepted and roughly 7% to 10% of messages get a reply, with wide differences by industry and country. Compare your numbers with your own past campaigns as much as with any benchmark.'),
        ('Should I send a connection request with or without a note?',
         'With a short, specific note in most cases. In 2025 data cited by Belkins, requests with a personalized note were accepted slightly less often but got an 8.2% reply rate, versus 5.3% without a note.'),
        ('How long should a LinkedIn outreach message be?',
         'Two or three short sentences. In Expandi data, first messages of about 151 to 200 characters replied above average, while messages over 500 characters replied below average.'),
        ('How many follow up messages should I send on LinkedIn?',
         'Up to three messages in total, a few days apart. Expandi found three message sequences got the best reply rate, and five or more messages did worse than a single message.'),
        ('How many connection requests can I send per week on LinkedIn?',
         'LinkedIn does not publish a number. Many sellers observe a limit of about 100 invitations a week, and LinkedIn can restrict accounts that send many invitations in a short time. Fewer, better targeted requests are safer and get more replies.'),
        ('Are LinkedIn automation tools allowed?',
         'No. LinkedIn prohibits bots and third party software that automate activity on the site, and accounts that use them can be restricted. Use tools for research and drafting, and keep sending in human hands at a human pace.'),
        ('Do AI written LinkedIn messages work?',
         'They work about as well on replies, but in Expandi data human written messages earned about 12% more acceptance. The best results come from AI research and drafting with a person reviewing every message before it is sent.'),
    ],
}
