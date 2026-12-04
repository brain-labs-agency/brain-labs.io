# Spec for blog/account-research-before-first-email.html. Build: python3 tools/blogkit.py tools/posts/account-research-before-first-email.py
EXT = ' target="_blank" rel="noopener"'
CAL = 'https://cal.com/vero-grados-bl-agency/bl-meetings'


def a(href, text):
    return f'<a href="{href}"{EXT}>{text}</a>'


GARTNER_REPFREE = 'https://www.gartner.com/en/newsroom/press-releases/2026-03-09-gartner-sales-survey-finds-67-percent-of-b2b-buyers-prefer-a-rep-free-experience'
GARTNER_VALIDATE = 'https://www.gartner.com/en/newsroom/press-releases/2026-05-20-gartner-survey-finds-sixty-nine-percent-of-b-two-b-buyers-turn-to-sales-reps-to-validate-ai-generated-insights'
TECHCRUNCH = 'https://techcrunch.com/2024/12/26/ai-sdr-startups-are-booming-so-why-are-vcs-wary'
COGNISM_DECAY = 'https://www.cognism.com/blog/data-decay'
DNB = 'https://www.dnb.com/en-us/blog/sales/6-best-practices-contact-data-management.html'
COGNISM_RESEARCH = 'https://www.cognism.com/blog/how-to-research-a-company-for-sales'
GONG = 'https://www.gong.io/blog/cold-call-stats'
APOLLO_LIMITS = 'https://www.apollo.io/insights/what-are-the-limitations-of-current-ai-sdr-tools'

fig1 = figure(1, bar_chart('What B2B buyers told Gartner in 2025 surveys', [
    ('Prefer to validate AI insights with a rep', 69),
    ('Prefer a rep-free buying experience', 67),
    ('Expect misleading info from GenAI', 51),
    ('Expect misleading info from a rep', 49),
], unit='%', vmax=100, highlight=('Prefer to validate AI insights with a rep',)),
    f'From two Gartner surveys of about 645 B2B buyers each, fielded August to September 2025: {a(GARTNER_REPFREE, "the rep-free study")} and {a(GARTNER_VALIDATE, "the AI validation study")}. Buyers do not want a generic pitch, but they still turn to a rep who can add something they could not find alone.')

fig2 = figure(2, table(['What to look for', 'Where to find it', 'What it tells you'], [
    ['<b>Fit</b>: industry, size, model, location', 'Company site, LinkedIn company page, public filings', 'Whether the account belongs on the list at all'],
    ['<b>Trigger</b>: funding, new leader, expansion, launch', 'Press releases, news, funding databases, LinkedIn posts', 'Why now, and the opening line of the email'],
    ['<b>Priorities</b>: open roles and job descriptions', 'Careers page, job boards', 'What the company is trying to fix this quarter'],
    ['<b>Tools</b>: the stack they already use', 'Job descriptions, integrations pages, case studies', 'What you replace, connect to or avoid'],
    ['<b>Person</b>: role, tenure, what they talk about', 'LinkedIn profile and posts, podcasts, conference talks', 'Who owns the problem and how they describe it'],
    ['<b>History with you</b>: past deals, visits, contacts', 'Your CRM, email history, website visits', 'Whether this is a cold or a warm first touch'],
]), 'The six things worth checking before a first email, where each one lives and what it changes in the message. You rarely need all six; you always need fit, one trigger and the right person.')

fig3 = figure(3, steps('A research routine for one account in about ten minutes', [
    ('Fit check', 'Two minutes: in or out'),
    ('Trigger', 'Why now'),
    ('Person', 'Who owns it'),
    ('Angle', 'One sentence'),
    ('Review', 'A person checks'),
], accent=('Angle',)),
    'A short routine keeps research from turning into an afternoon on one account. The output is one sentence that explains why you are writing to this person now.')

POST = {
    'slug': 'account-research-before-first-email',
    'title': 'Account research before the first email: what to look for',
    'h1': 'Account research before the <em>first</em> email: what to look for',
    'description': 'How to research a B2B account before outbound: the fit checks, triggers, priorities and people worth looking up, where to find them, how long to spend, and how to turn research into one line that earns a reply.',
    'category': 'Outbound',
    'date': '2026-12-04',
    'date_label': 'December 4, 2026',
    'hero_img': 'cover-account-research-before-first-email',
    'card_img': 'cover-account-research-before-first-email',
    'card_title': 'Account research before the first email: what to look for',
    'card_text': 'The fit checks, triggers and people worth looking up before you write, and how to keep it to ten minutes.',
    'takeaways': [
        'Good account research answers three questions before you write: does this company fit, why would they care now, and who owns the problem. Everything else is optional.',
        'The best triggers are public: funding, a new leader, open roles, an expansion or a launch. Job descriptions are the most underused source because they say what a company is trying to fix.',
        'Contact data goes stale fast. Commonly cited estimates put B2B data decay at roughly a fifth to a third of records each year, so check the person still holds the role before you send.',
        'Research only matters if it changes the message. Turn it into one specific sentence about why you are writing now, and have a person check it before it goes out.',
    ],
    'intro': (
        '<p>Most cold emails fail before anyone reads them, because nothing in them shows the sender looked at the company. Buyers notice. Gartner found that ' + a(GARTNER_REPFREE, '67% of B2B buyers now prefer a rep-free experience') + ', which means a first email has to offer something the buyer could not get from a quick search. Account research is how you find that something.</p>'
        '<p>This guide covers what to look for before the first email, where to find it, how long to spend, how to turn research into a message, and how AI agents and people can split the work. Each section starts with the direct answer.</p>'
    ),
    'cta': {
        'inline_lead': 'Want every account researched before anyone writes to it?',
        'inline_text': 'Book a 30 minute call to see the Agent Base: AI agents research each account and draft the first email, and a dedicated Agent Base manager checks every one before it is sent.',
        'href': CAL,
        'target': EXT,
        'button': 'Book a call',
        'band_label': 'The Agent Base',
        'band_h2': 'Research first. <em>Then</em> write.',
        'band_text': 'Scout finds accounts with a reason to talk, Lens researches each one and Quill drafts a first email built on that research. Your dedicated Agent Base manager reviews every message before it reaches a buyer.',
    },
    'sections': [
        ('why-research', 'Why research before the first email matters', (
            '<p>Research matters because a first email only earns a reply when it gives a specific reason for writing to this company now. Without research, the only reason you can give is that you sell something, and buyers delete those emails in seconds.</p>'
            '<p>Cold email has become harder, not easier. In late 2024, Docket founder Arjun Pillai told ' + a(TECHCRUNCH, 'TechCrunch') + ' that reply rates on cold emails had fallen by at least half over the previous two years, as AI tools made it cheap to send more generic messages. When everyone can send more, the emails that stand out are the ones that show real knowledge of the account.</p>'
            + fig1 +
            '<p>Buyers also say they want useful input from sellers, not less of it. In a second ' + a(GARTNER_VALIDATE, 'Gartner survey') + ', 69% of B2B buyers said they prefer to validate AI-generated insights with sales reps, and they used an average of seven information sources during a purchase. A rep who arrives with a relevant observation about the buyer\'s business has a place in that process. A rep who arrives with a template does not.</p>'
            '<p>Research also protects your market. Every account you email badly is harder to reach later, and in a small market you cannot afford to waste many. Ten minutes of research is cheap compared with burning a good account on a message that never had a chance.</p>'
            '<p>Finally, research is how you decide <b>not</b> to write. A quick check often shows that an account is too small, already uses a competitor it just renewed, or has no one in the right role. Skipping those accounts is one of the easiest ways to raise reply rates.</p>'
        )),
        ('what-to-look-for', 'What to look for: the six things worth checking', (
            '<p>Before a first email, check six things: fit, a trigger, the company\'s current priorities, the tools it uses, the person you are writing to, and any history the account already has with you. Fit, one trigger and the right person are required; the other three improve the message when you can find them quickly.</p>'
            + fig2 +
            '<p><b>Fit.</b> Confirm the account matches your ideal customer profile: industry, size, business model, location and anything else that decides whether you can help. This is a yes or no check, and it comes first so you do not spend time on accounts that should not be on the list.</p>'
            '<p><b>Trigger.</b> Look for a recent event that makes your offer more relevant now: a funding round, a new executive, an acquisition, a new office or market, a product launch, or a public complaint about a problem you solve. A trigger is what turns "we help companies like yours" into "I saw you just opened in Texas".</p>'
            '<p><b>Priorities.</b> Read the company\'s open roles. A job description lists the tools a team uses, the problems it is trying to fix and the goals for the quarter. ' + a(COGNISM_RESEARCH, 'Cognism\'s guide to company research') + ' makes the same point: a company hiring for a role tells you where it is investing.</p>'
            '<p><b>Tools.</b> Knowing the stack tells you whether you replace something, connect to something, or should not bother. Integrations pages, case studies and job descriptions often name the tools outright.</p>'
            '<p><b>Person.</b> Find the person who owns the problem, not just the most senior title. Check their role, how long they have been in it and what they post or speak about. Someone three months into a new role is often more open to change than someone who built the current setup.</p>'
            '<p><b>History.</b> Check your own CRM before you write. A past deal, an old conversation or a recent website visit changes the email completely, and nothing looks worse than a cold introduction to someone who already spoke with your team.</p>'
        )),
        ('where-to-find', 'Where to find it: the sources that pay off', (
            '<p>The most useful account research comes from a handful of public sources: the company\'s own website, its LinkedIn page and people, its careers page, recent news and press releases, and your own CRM. Paid tools speed this up, but they are a starting point, not the answer.</p>'
            '<ul><li><b>Company website.</b> The homepage, product pages, customer stories and blog show how the company describes itself and who it sells to. Use their words in your email, not yours.</li>'
            '<li><b>LinkedIn.</b> The company page shows headcount trends and recent posts. Individual profiles show who joined recently, who owns which area and what people care about publicly.</li>'
            '<li><b>Careers page and job boards.</b> Job descriptions are the most underused source in outbound. They are written by the team itself and describe current priorities in plain language.</li>'
            '<li><b>News and press releases.</b> Funding, partnerships, launches, leadership changes and expansions are all triggers. Funding databases such as Crunchbase help for venture-backed companies.</li>'
            '<li><b>Podcasts, talks and interviews.</b> Leaders often explain their priorities in detail on a podcast. One quote from a recent episode makes a better opening than any template.</li>'
            '<li><b>Your CRM and email history.</b> Always check before you write, especially if several people on your team prospect the same market.</li></ul>'
            '<p><b>A note on contact data.</b> Data providers are useful for finding emails and direct dials, but the data ages quickly. Cognism, which sells contact data, cites a HubSpot estimate that ' + a(COGNISM_DECAY, '22.5% of B2B data goes bad each year') + ', and Dun and Bradstreet has described a common rule of thumb of ' + a(DNB, 'about 30% a year') + '. Both are data vendors, so treat the exact figure loosely. The lesson holds either way: before you send, confirm the person still works there and still holds the role, usually with a quick look at their LinkedIn profile.</p>'
            '<p>Apollo, which also sells data and AI outbound tools, goes as far as saying in a ' + a(APOLLO_LIMITS, '2026 article') + ' that data decay is the root cause of most AI SDR failures. Whether or not that is true for every tool, stale data hurts any sender, human or AI.</p>'
        )),
        ('how-long', 'How long to spend researching each account', (
            '<p>Spend about two minutes deciding whether an account fits, and up to ten more on the accounts that do. The right amount depends on the value of the account: a short check is enough for a broad list, and your top accounts deserve real depth.</p>'
            + fig3 +
            '<p>A practical way to tier the work:</p>'
            '<ul><li><b>Tier 1: your most valuable accounts.</b> A handful of companies where one deal would matter a lot. Research the company, two or three people on the buying team and the last few months of news. Write each email by hand.</li>'
            '<li><b>Tier 2: good fit accounts.</b> The core of your list. Confirm fit, find one trigger and the right person, and write one specific opening line. This is the ten minute routine above.</li>'
            '<li><b>Tier 3: broad accounts.</b> Fit confirmed, but no trigger found. Personalize by segment, such as industry or role, and keep these out of your first wave until you find a reason to write.</li></ul>'
            '<p>The common mistake is spending forty minutes on one account and writing a long email that lists everything you found. Research is for choosing what to say, not for proving you did your homework. Most of what you find should never appear in the email.</p>'
            '<p>The other mistake is the opposite: a "personalized" line that took ten seconds and says nothing, such as complimenting a recent post without connecting it to anything. Buyers can tell the difference between a detail that was looked up and a detail that matters.</p>'
            '<p>Timebox the work. Set a fixed number of accounts per research block, and if you cannot find a trigger within the time you set, move the account to a later tier instead of forcing it.</p>'
        )),
        ('research-to-message', 'How to turn research into the first email', (
            '<p>Turn research into one sentence that explains why you are writing to this person now, then connect that sentence to one problem you solve. If the research does not change the first two lines of the email, it has not been used.</p>'
            '<p>A simple structure works for most first emails:</p>'
            '<ol><li><b>The observation.</b> One specific thing you noticed: "You are hiring three SDRs in Austin", or "You mentioned on a recent podcast that onboarding new reps takes too long."</li>'
            '<li><b>The implication.</b> What that usually means for a company like theirs: "Teams that add reps that fast often find the first months go to list building instead of selling."</li>'
            '<li><b>The offer.</b> One way you help with exactly that, in a sentence.</li>'
            '<li><b>The ask.</b> A low-effort question, such as whether it is worth a short conversation.</li></ol>'
            '<p>Keep the observation factual and checkable. Guessing at someone\'s feelings or problems ("you must be struggling with...") reads as presumptuous. Pointing to something public and asking whether it applies reads as respectful.</p>'
            '<p>On the phone, the same research gives you the reason for the call. In Gong\'s ' + a(GONG, 'analysis of cold calls') + ', stating the reason for the call raised success 2.1 times. Research is where that reason comes from, whether the first touch is an email, a LinkedIn message or a call.</p>'
            '<p><b>Avoid three traps.</b> Do not mention something so personal it feels like surveillance, such as a family post. Do not lead with praise you do not mean. And do not reuse the same "trigger" for an entire list, because buyers compare notes, and a dozen people at the same company receiving the same "congrats on the funding" email undoes the point.</p>'
            '<p>For how this changes when software writes the email, see ' + '<a href="/blog/ai-sdr-vs-human-sdr">AI SDR vs human SDR</a>' + '.</p>'
        )),
        ('ai-and-people', 'How AI agents and people can split the research', (
            '<p>AI agents are well suited to the gathering part of account research: reading websites, job posts, news and profiles at speed and summarizing what changed. People are better at the judgement part: deciding which finding matters, whether the account fits, and what is appropriate to mention.</p>'
            '<p>A workable split looks like this:</p>'
            '<ul><li><b>Agents gather.</b> For every account on the list, an agent pulls the company description, recent news, open roles, likely tools and the people in the target roles, with a link to each source.</li>'
            '<li><b>Agents flag.</b> The agent highlights possible triggers and anything that suggests the account does not fit, such as a recent acquisition by a competitor.</li>'
            '<li><b>People decide.</b> A person reviews the brief, confirms fit, chooses the one finding worth leading with and checks that the contact is current.</li>'
            '<li><b>Agents draft, people approve.</b> An agent drafts the email around the chosen finding, and a person edits and approves it before it goes out.</li></ul>'
            '<p>The source links matter. AI tools can state outdated or wrong details with confidence, and Gartner found that ' + a(GARTNER_VALIDATE, '51% of buyers expect to meet misleading information from GenAI') + '. A first email built on a wrong fact is worse than a plain one. When every finding links to its source, the reviewer can check it in seconds.</p>'
            '<p>This is the model behind the Agent Base. <b>Scout</b> finds accounts with a reason to talk now, <b>Lens</b> researches each one and links its sources, <b>Quill</b> drafts the first email from that research, <b>Relay</b> sends at a safe pace, <b>Echo</b> sorts the replies and <b>Atlas</b> briefs every booked meeting. A dedicated Agent Base manager reviews the research and approves every email before it reaches a buyer.</p>'
            '<p>If you would rather have your own reps doing this work, our ' + '<a href="/talent">talent team</a>' + ' places bilingual SDRs from Latin America who are screened on research and writing as well as on the phone.</p>'
        )),
        ('checklist', 'A pre-send checklist for every account', (
            '<p>Before any first email goes out, a person should be able to answer yes to six questions. If any answer is no, fix it or hold the email.</p>'
            '<ol><li><b>Does the account fit?</b> It matches the ideal customer profile you agreed on, and nothing found in research rules it out.</li>'
            '<li><b>Is there a reason to write now?</b> The email names one specific, recent and public trigger, or it is honest that it is writing because of the segment.</li>'
            '<li><b>Is this the right person?</b> They own the problem, and their role and company are current as of this week.</li>'
            '<li><b>Is every fact correct?</b> Each detail in the email links back to a source someone has checked.</li>'
            '<li><b>Have we spoken before?</b> The CRM shows no open deal, recent conversation or other rep already working the account.</li>'
            '<li><b>Would you send it to a peer?</b> The tone is respectful, the detail is relevant rather than personal, and the ask is easy to answer.</li></ol>'
            '<p>This checklist takes less than a minute once the research is done, and it catches the errors that cost the most: the wrong person, the stale title, the duplicate outreach and the clumsy personal detail.</p>'
            '<p>Track the results by tier and by trigger type. Over a few weeks you will see which triggers lead to replies and meetings in your market, and you can spend more of your research time looking for those. If you work with an outside team, ask them how they research accounts and who checks the work. Our list of ' + '<a href="/blog/questions-to-ask-outsourced-sdr-agency">questions to ask an outsourced SDR agency</a>' + ' includes that question for a reason.</p>'
        )),
    ],
    'conclusion': (
        '<p>Account research is not about knowing everything about a company. It is about finding the one thing that makes your first email worth reading. Here is the short version:</p>'
        '<ol><li><b>Check fit first,</b> and drop accounts that do not belong on the list.</li>'
        '<li><b>Find one trigger and the right person:</b> news, leadership changes and job descriptions are the best sources.</li>'
        '<li><b>Confirm the contact is current,</b> because contact data ages quickly.</li>'
        '<li><b>Timebox by tier:</b> depth for your best accounts, a ten minute routine for the core list.</li>'
        '<li><b>Use the research in the first two lines,</b> and have a person check every fact before sending.</li></ol>'
        '<p>If you want to see how agents and a dedicated Agent Base manager would research and write to your market, <a href="' + CAL + '"' + EXT + '>book a call</a>.</p>'
    ),
    'faq': [
        ('What should I research before sending a cold email?',
         'At minimum, check that the company fits your ideal customer profile, find one recent trigger that makes your offer relevant now, and confirm the person owns the problem and is still in the role. Priorities, tools and your own CRM history improve the email when you can find them quickly.'),
        ('How long should account research take?',
         'About two minutes to decide whether an account fits, and up to ten more for accounts that do. Your highest-value accounts deserve deeper research and hand-written emails; broad accounts can be personalized by segment.'),
        ('What are the best sources for account research?',
         'The company website, LinkedIn company and employee pages, the careers page and job descriptions, recent news and press releases, podcasts or talks by leaders, and your own CRM. Paid data tools are useful for contact details but should be checked.'),
        ('What is a trigger event in sales?',
         'A recent, public change that makes your offer more relevant: a funding round, a new executive, an acquisition, a new office or market, a product launch or a hiring push. A trigger gives you a specific reason to write now.'),
        ('How do I use research in a cold email without being creepy?',
         'Stick to professional, public information about the company and the role, connect it to a problem you solve, and ask whether it applies. Avoid personal details, guessing at feelings and empty compliments.'),
        ('Can AI do account research for outbound?',
         'AI agents are good at gathering and summarizing public information at speed. A person should still confirm fit, choose which finding matters, check the facts against their sources and approve the email before it is sent.'),
        ('How often should I refresh account research?',
         'Check the contact and look for new triggers just before each first touch, and again before any new sequence on an old account. Contact data and company situations change quickly, so research from a few months ago should be treated as a starting point.'),
    ],
}
