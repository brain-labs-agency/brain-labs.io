# Spec for blog/hire-sales-reps-latin-america-agency-direct-eor.html. Build: python3 tools/blogkit.py tools/posts/hire-sales-reps-latin-america-agency-direct-eor.py
EXT = ' target="_blank" rel="noopener"'


def a(href, text):
    return f'<a href="{href}"{EXT}>{text}</a>'


PAYONEER = 'https://www.payoneer.com/resources/workforce-management/employer-of-record/employer-of-record-vs-staffing-agency/'
HOWDY = 'https://www.howdy.com/blog/employer-of-record-latam'
BAKER = 'https://resourcehub.bakermckenzie.com/en/resources/contingent-worker-misclassification-risk-map-and-comparison-tool-new/latin-america/colombia/topics/overall-risk-information'
DEEL = 'https://www.deel.com/blog/colombia-employee-misclassification-risks-and-best-practices/'
RIPPLING = 'https://www.rippling.com/blog/worker-classification-in-colombia'
LITTLER = 'https://www.littler.com/news-analysis/asap/mexico-subcontracting-reform-has-been-published'

fig1 = figure(1, table(['', 'Direct (contractor)', 'Employer of Record (EOR)', 'Talent agency'], [
    ['<b>Who finds the candidate</b>', 'You', 'You (most EORs do not recruit)', 'The agency'],
    ['<b>Who is the legal employer or contracting party</b>', 'You, through a contract with the rep', 'The EOR, in the rep\'s country', 'Depends on the model: the agency, or you after a direct placement'],
    ['<b>Who manages the daily work</b>', 'You', 'You', 'You'],
    ['<b>Who handles local labor and tax rules</b>', 'You and the rep', 'The EOR', 'The agency, when it is the contracting party'],
    ['<b>Classification risk for you</b>', 'Highest, if the role looks like employment', 'Low, if the EOR is set up properly', 'Low to moderate, depending on how the agency is structured'],
    ['<b>Speed to a first interview</b>', 'Your own hiring cycle', 'Your own hiring cycle', 'Usually the fastest'],
    ['<b>Best when</b>', 'Short, truly independent projects', 'You found the person and want them as an employee', 'You need sourcing and screening as well as a simple contract'],
]), 'The three common ways US companies hire sales reps in Latin America. The key differences are who finds the person and who carries the legal relationship. Definitions follow '
    + a(PAYONEER, 'Payoneer\'s comparison') + ': an EOR "solves the legal employment problem," while a staffing agency solves the talent sourcing one.')

fig2 = figure(2, steps('Choosing a hiring model in four questions', [
    ('Have a candidate?', 'if not, you need sourcing'),
    ('Full time, your hours?', 'then it looks like a job'),
    ('Want them on payroll?', 'EOR or own entity'),
    ('Need flexibility?', 'agency contract'),
], accent=('Full time, your hours?',)),
    'Most sales roles answer yes to the second question: a rep who works your hours, follows your playbook and reports to your manager can look like an employee under labor tests such as Colombia\'s, whatever the contract says. See '
    + a(BAKER, 'Baker McKenzie on Colombia') + '.')

fig3 = figure(3, table(['Ask this', 'Why it matters'], [
    ['<b>Who is the legal employer or contracting party for the rep?</b>', 'Tells you who carries the labor and tax obligations in the rep\'s country'],
    ['<b>Who sources and screens candidates, and how?</b>', 'Most EORs only handle employment, so you may still need to recruit yourself'],
    ['<b>How is sales skill tested before I see a profile?</b>', 'A CV and a language test do not show whether someone can open a cold conversation'],
    ['<b>What happens if the hire does not work out?</b>', 'Look for a written replacement period and a clear notice period'],
    ['<b>Can I hire the rep directly later?</b>', 'Many agencies allow it under agreed conversion terms; get them in writing up front'],
    ['<b>How is the arrangement structured in each country?</b>', 'Rules differ: Mexico\'s 2021 reform, for example, restricts supplying staff to another company'],
]), 'Six questions to ask any agency or EOR before you sign, whichever model you choose.')

POST = {
    'slug': 'hire-sales-reps-latin-america-agency-direct-eor',
    'title': 'Hiring sales reps in Latin America: agency, direct or EOR?',
    'h1': 'Hiring sales reps in Latin America: agency, direct or <em>EOR</em>?',
    'description': 'The three ways US companies hire sales reps in Latin America: directly as contractors, through an Employer of Record, or through a talent agency. Who recruits, who employs and how to choose.',
    'category': 'Hiring',
    'date': '2026-11-30',
    'date_label': 'November 30, 2026',
    'hero_img': 'cover-hire-sales-reps-latin-america-agency-direct-eor',
    'card_img': 'cover-hire-sales-reps-latin-america-agency-direct-eor',
    'card_title': 'Hiring sales reps in Latin America: agency, direct or EOR?',
    'card_text': 'Directly as a contractor, through an Employer of Record, or through a talent agency. Who finds the rep, who employs them and which model fits a sales role.',
    'takeaways': [
        'There are three common ways to hire a sales rep in Latin America: directly as a contractor, through an Employer of Record (EOR), or through a talent agency. The main differences are who finds the person and who carries the legal relationship.',
        'Hiring a full time rep directly as a contractor carries the most risk. A rep who works your hours, follows your playbook and reports to your manager can look like an employee under local law, whatever the contract says.',
        'An EOR becomes the legal employer and handles payroll and compliance, but most EORs do not recruit. You still need to find and assess the rep yourself.',
        'A talent agency sources and screens candidates, and often handles the contract as well. Ask who the legal party is, how sales skill is tested and what happens if the hire does not work out.',
    ],
    'intro': (
        '<p>Once a US company decides to hire a sales rep in Latin America, the next question is not where to find them but how to hire them. Someone has to sign the contract, pay the rep, follow local labor and tax rules, and, before any of that, find and screen the right person.</p>'
        '<p>There are three common ways to do it: hire directly as a contractor, use an Employer of Record (EOR), or work through a talent agency. This guide explains what each one involves, where the risks sit, how rules differ by country and how to choose for a sales role in particular. It is written for founders and sales leaders at US B2B companies. It is not legal or tax advice, and for anything beyond a first decision you should speak to counsel in the rep\'s country.</p>'
    ),
    'cta': {
        'inline_lead': 'Rather skip the sourcing and the paperwork?',
        'inline_text': 'Tell us the role, who you sell to and the hours you need covered. We come back with three bilingual profiles from Latin America within 72 hours, already interviewed in English and tested on a live cold call roleplay.',
        'href': '/talent',
        'button': 'Request profiles',
        'band_label': 'Hire sales talent',
        'band_h2': 'Three <em>vetted</em> reps. One simple contract.',
        'band_text': 'Bilingual SDRs, account executives, sales ops and customer success professionals from Latin America, screened by people who run outbound every day. Profiles in 72 hours, the engagement model that fits your team and replacement in the first 30 days.',
    },
    'sections': [
        ('short-answer', 'The three ways to hire, in short', (
            '<p>You can hire a Latin American sales rep directly as an independent contractor, through an Employer of Record that becomes their legal employer, or through a talent agency that finds them and often holds the contract too. For most full time sales roles, the choice comes down to two questions: do you already have the right person, and who should carry the legal relationship?</p>'
            '<p>The three models solve different problems. ' + a(PAYONEER, 'Payoneer') + ' defines an EOR as "a third-party organization that serves as the legal employer for your worker," and a staffing agency as "a talent sourcing firm" that "finds, screens, and places candidates into your open roles." Hiring directly means you do both jobs yourself.</p>'
            + fig1 +
            '<p>In every model, you manage the rep\'s day to day work: the accounts they call, the playbook they follow and the meetings they book. What changes is who found them, who signs with them and who answers to the local authorities if the arrangement is challenged.</p>'
                    )),
        ('direct', 'Hiring directly as a contractor', (
            '<p>Hiring directly means you find the rep yourself and sign an independent contractor agreement with them. It is the simplest setup on paper, but for a full time sales role it carries the most risk, because local labor law looks at how the work is actually done, not at what the contract calls it.</p>'
            '<p>Colombia is a good example, since it is one of the most common countries for US sales hires. ' + a(DEEL, 'Deel') + ' summarizes the Colombian tests in three questions: is the worker under the company\'s "control, instructions, and authority"; do they receive regular payments "rather than project-based fees"; and must they "personally perform their tasks" without delegating? ' + a(BAKER, 'Baker McKenzie') + ' adds that in Colombia "substance prevails over form for employment matters."</p>'
            '<p>Now think about a typical SDR role: your hours, your CRM, your scripts, a weekly one to one with your sales manager and monthly pay. That is close to the textbook description of employment. ' + a(RIPPLING, 'Rippling') + ' notes that under Colombian rules "employers aren\'t allowed to interfere with the execution of a contractor\'s tasks," which is hard to square with coaching a rep on their calls.</p>'
            '<p>The consequences of getting it wrong can include back wages and benefits, unpaid social security and pension contributions, severance and fines. Rippling also reports that Colombia\'s social security authority, the UGPP, "has become more aggressive in investigating foreign companies" that hire local contractors.</p>'
            '<p>Direct contracting can still fit some situations: a short project with a clear deliverable, a consultant who works for several clients and sets their own hours, or a specialist brought in to build a playbook. For a rep who will sit inside your team for years, it is usually the wrong tool.</p>'
        )),
        ('eor', 'What an Employer of Record does, and what it does not', (
            '<p>An Employer of Record legally employs the rep in their country on your behalf. It signs the local employment contract, runs payroll, withholds taxes and provides the benefits the law requires, while you direct the daily work. What most EORs do not do is find the rep for you.</p>'
            '<p>' + a(HOWDY, 'Howdy') + ' describes the arrangement as one where the EOR "legally employs your Latin American teammates on your behalf," while the company "directs the day-to-day work." Payoneer is explicit about the limit: "an employer of record is not a recruitment service." Some providers now combine local recruiting with employment, so it is worth asking, but the default assumption should be that you bring the candidate.</p>'
            '<p>An EOR is a good fit when:</p>'
            '<ul><li><b>You already have the person.</b> A referral, a former colleague or a candidate you found yourself.</li>'
            '<li><b>You want them as a full employee.</b> With local benefits and the protections of an employment contract, which can help retention.</li>'
            '<li><b>You plan to stay in the country for years.</b> But not at a scale where your own entity makes sense yet.</li></ul>'
            '<p>The trade-offs are real too. The EOR is the legal employer, so termination follows local employment law, with notice and severance rules that are stricter than many US founders expect. Howdy also points out that the split between who employs and who manages "can blur reporting lines if communication is unclear," and that moving staff later to your own entity takes planning.</p>'
                    )),
        ('agency', 'What a talent agency adds', (
            '<p>A talent agency finds and screens candidates for you, and in many models it also holds the contract with the rep, so you get one agreement and one invoice. The main thing it adds is sourcing and assessment: you meet a short list instead of reading hundreds of applications.</p>'
            '<p>Agency models vary a lot, so the first thing to understand is the structure. In some, the agency places the person and steps away, and you become the employer. In others, the agency remains the contracting party for the length of the engagement. Payoneer notes that for permanent placements, "your company becomes responsible for the employment relationship after the placement," while in temporary placements the agency may stay the employer of record for the assignment.</p>'
            '<p>For sales roles, the quality of the screening matters more than the paperwork. A generalist recruiter can confirm English level and years of experience, but cannot easily tell whether a candidate will hold a cold conversation with a US operations director. Ask how candidates are tested before you see them, and by whom.</p>'
            '<p>This is the model we run at BL Agency for sales talent. In short:</p>'
            '<ul><li><b>Three profiles in 72 hours.</b> Every candidate is interviewed in English by our sales team and put through a live cold call roleplay before you see them.</li>'
            '<li><b>You interview and decide.</b> You meet candidates directly. There is no candidate you never get to speak to.</li>'
            '<li><b>Flexible engagement.</b> Most engagements run as contractors invoicing through us, so you get one monthly invoice. If you would rather hire directly, we structure it that way. We agree the model before you interview anyone.</li>'
            '<li><b>Replacement in the first 30 days.</b> After that the engagement runs month to month, with 30 days notice on either side, and you can convert the rep to a direct hire under terms agreed in the contract.</li></ul>'
        )),
        ('countries', 'How the rules differ by country', (
            '<p>Each Latin American country has its own labor, tax and social security rules, so the right structure in Colombia may not be the right one in Mexico or Argentina. Before you commit to a model, check how it applies in the specific country where your rep lives.</p>'
            '<p>Two examples show how much the details matter:</p>'
            '<ul><li><b>Colombia.</b> Beyond the employment tests above, ' + a(BAKER, 'Baker McKenzie') + ' notes that temporary workers supplied by an agency "will be deemed direct employees of the contracting entity if the legal requirements are not met," and that pension rights "are not subject to the statute of limitations." Any agency or EOR you use should be set up properly under Colombian law.</li>'
            '<li><b>Mexico.</b> A 2021 labor reform "expressly prohibits subcontracting," which ' + a(LITTLER, 'Littler') + ' explains as "the practice of providing or making available workers for the benefit of another person or legal entity." Specialized services are still allowed when the provider is registered with the Ministry of Labor and the work is not part of the client\'s core business, and the client "would be jointly and severally liable" for a provider\'s violations. If your rep is in Mexico, ask any provider exactly how the arrangement is structured.</li></ul>'
            '<p>Rules also change. Several countries in the region have tightened enforcement on contractor arrangements in recent years, and guidance written a few years ago may be out of date.</p>'
            '<p>If you are still deciding on the country itself, our guide to <a href="/blog/hire-sales-reps-colombia-argentina-mexico">hiring sales reps in Colombia, Argentina or Mexico</a> compares the three biggest markets.</p>'
        )),
        ('choose', 'How to choose the right model for a sales role', (
            '<p>Choose by answering four questions in order: do you already have a candidate, will the role be full time on your hours, do you want the rep on a local payroll, and how much flexibility do you need? For most first sales hires, the answers point to an agency or an EOR, not a direct contractor agreement.</p>'
            + fig2 +
            '<ul><li><b>No candidate yet, full time role.</b> A talent agency, because you need sourcing and screening as much as you need a contract.</li>'
            '<li><b>You found the person and want them as an employee.</b> An EOR, which handles the employment while you handle the work.</li>'
            '<li><b>A short project with a clear deliverable.</b> A direct contractor agreement can work, provided the person really works independently.</li>'
            '<li><b>A large team in one country.</b> Eventually, your own legal entity. Many companies start with an agency or an EOR and move later.</li></ul>'
            '<p>Whichever model you choose, the rest of the hiring process does not change. You still need a clear role, a structured interview and a real onboarding plan. Our guides on <a href="/blog/sdr-interview-process">how to run a 20 minute SDR screen</a> and the <a href="/blog/sdr-onboarding-plan">SDR onboarding plan for the first 90 days</a> cover both.</p>'
        )),
        ('questions', 'Questions to ask any provider before you sign', (
            '<p>Before signing with an agency or an EOR, ask who the legal party is, who sources and screens candidates, how sales skill is tested, what happens if the hire does not work out, whether you can hire the rep directly later and how the arrangement is structured in the rep\'s country. Clear written answers to these six questions prevent most surprises.</p>'
            + fig3 +
            '<p>Watch for vague answers on the first and last questions in particular. "We take care of compliance" is not an answer to "who is the legal employer, and in which country is the contract signed?" A good provider will explain the structure in a few sentences and put it in the agreement.</p>'
                    )),
    ],
    'conclusion': (
        '<p>There is no single best way to hire a sales rep in Latin America, but there is a best fit for most first hires. If you do not have a candidate yet and the role is full time on your hours, you need someone to find and screen the rep, and a contract structure that matches how the work is really done.</p>'
        '<p>To recap:</p>'
        '<ol><li><b>Know the three models.</b> Direct contractor, Employer of Record and talent agency.</li>'
        '<li><b>Be careful with direct contracts.</b> A full time rep on your hours can look like an employee, whatever the contract says.</li>'
        '<li><b>Use an EOR for people you already found.</b> It handles employment, not recruiting.</li>'
        '<li><b>Use an agency when you need sourcing.</b> And ask how it tests sales skill, not only English.</li>'
        '<li><b>Check the country rules.</b> Colombia and Mexico, for example, treat staff supply very differently.</li>'
        '<li><b>Get the answers in writing.</b> Legal party, screening, replacement, conversion and structure.</li></ol>'
        '<p>If you want to meet three vetted bilingual reps without running the search yourself, <a href="/talent">request profiles</a>. Tell us the role and the hours, and we will come back within 72 hours.</p>'
    ),
    'faq': [
        ('Can a US company hire someone in Latin America as an independent contractor?',
         'Yes, it is legal to engage a true independent contractor. The risk comes when the role works like a job: fixed hours, your tools and playbook, a manager and monthly pay. Many Latin American countries look at how the work is done, not at what the contract says.'),
        ('What is an Employer of Record?',
         'An Employer of Record is a company that legally employs a worker in their country on your behalf. It signs the local employment contract, runs payroll and handles tax and benefits, while you direct the daily work.'),
        ('Does an EOR find candidates for me?',
         'Usually not. Most EORs handle employment and compliance, not recruiting, so you bring the candidate. Some providers combine both, so ask before you sign.'),
        ('What is the difference between an EOR and a staffing or talent agency?',
         'An EOR solves the legal employment problem, while an agency solves the sourcing problem. A talent agency finds and screens candidates, and depending on its model may also hold the contract with the rep.'),
        ('Which model is best for a first SDR hire in Latin America?',
         'For most companies without a candidate yet, a talent agency that tests sales skill and holds a simple contract is the fastest and lowest risk start. If you already have the person, an EOR is a good option.'),
        ('Can I hire a rep directly after starting through an agency?',
         'Often yes. Many agencies allow conversion to a direct hire under terms agreed in the contract. At BL Agency, the conversion terms are set in the agreement before the rep starts.'),
        ('Is this legal advice?',
         'No. This guide explains the common models and the main risks. Labor and tax rules differ by country and change over time, so speak to local counsel before signing a direct contract.'),
    ],
}
