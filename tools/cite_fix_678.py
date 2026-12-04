"""Citation fixes for Chapters 6-8 (December 4, 2026). R = list of (find, replace)."""
L = open('source/doc-export.md').read().replace('*', '').replace('\\', '').split('\n')
def entry(prefix, lo, hi):
    hits = [l for l in L[lo-1:hi] if l.startswith(prefix)]
    assert len(hits) == 1, (prefix, hits)
    return hits[0]

KLEIN = entry('Klein, A., & Golub', 2833, 3230)
BEISCHEL_OLD = entry('Beischel, W. J.', 2104, 2467)
BEISCHEL = BEISCHEL_OLD.replace('23, 274–294', '23(3), 274–294')
MIZOCK = 'Mizock, L., & Lundquist, C. (2016). Missteps in psychotherapy with transgender clients: Promoting gender sensitivity in counseling and psychological practice. Psychology of Sexual Orientation and Gender Diversity, 3(2), 148–155. https://doi.org/10.1037/sgd0000177'
DAVIS = 'Davis, D. E., DeBlaere, C., Owen, J., Hook, J. N., Rivera, D. P., Choe, E., Van Tongeren, D. R., Worthington, E. L., Jr., & Placeres, V. (2018). The multicultural orientation framework: A narrative review. Psychotherapy, 55(1), 89–100. https://doi.org/10.1037/pst0000160'
BORGOGNA = 'Borgogna, N. C., Brenner, R. E., & McDermott, R. C. (2021). Sexuality and gender invariance of the PHQ-9 and GAD-7: Implications for 16 identity groups. Journal of Affective Disorders, 278, 122–130. https://doi.org/10.1016/j.jad.2020.09.069'
BURKARD = 'Burkard, A. W., Johnson, A. J., Madson, M. B., Pruitt, N. T., Contreras-Tadych, D. A., Kozlowski, J. M., Hess, S. A., & Knox, S. (2006). Supervisor cultural responsiveness and unresponsiveness in cross-cultural supervision. Journal of Counseling Psychology, 53(3), 288–301. https://doi.org/10.1037/0022-0167.53.3.288'
RESTAR_OLD = entry('Restar, A.', 2104, 2467).split(' (2024)')[0]
RESTAR = 'Restar, A., Layland, E. K., Hughes, L., Dusic, E., Lucas, R., Bambilla, A. J. K., Martin, A., Shook, A., Karrington, B., Schwarz, D., Shimkin, G., Grandberry, V., Xanadu, X., Streed, C. G., Jr., Operario, D., Gamarel, K. E., & Kershaw, T.'
LEV8 = entry('Lev, A. I. (2004)', 3170, 3230)

R = [
 # Chapter 6
 ('(Ryan et al., 2009)', '(Ryan et al., 2009; Klein & Golub, 2016; James et al., 2016)'),
 (RESTAR_OLD, RESTAR),
 (BEISCHEL_OLD, BEISCHEL),
 ('Price, M. N., Green', KLEIN + '\nPrice, M. N., Green'),
 # Chapter 7, text
 ('literature that distinguishes affirming care from identity-focused care (Matsuno & Israel, 2018; Rider et al., 2019).',
  'literature that distinguishes affirming care from identity-focused care (Mizock & Lundquist, 2016).'),
 ('The broader multicultural literature has a name for this. Worthington and Dillon (2011) described the tendency for clinicians newly trained in multicultural competence to ',
  'Research on transgender clients’ experiences of therapy has a name for this: gender inflation, an exaggerated focus on gender (Mizock & Lundquist, 2016). It often shows up in clinicians newly trained in multicultural competence, who '),
 ('Matsuno and Israel (2018) distinguished between ', 'It helps to distinguish between '),
 ('This parallels the distinction Owen and colleagues (2011) drew between', 'This parallels a useful distinction between'),
 ('Clients consistently rate enacted competence as more important (Owen et al., 2011):',
  'Research on multicultural orientation centers on the first, and early evidence links it to therapy outcomes (Davis et al., 2018):'),
 ('Kivlighan and colleagues (2019) called', 'Davis and colleagues (2018) describe as'),
 ('As one client in a study by Applegarth and Nuttall (2016) put it, they came to be seen as a whole person, not as a transition story.',
  'Transgender clients name this kind of overfocus on gender among the missteps therapists make (Mizock & Lundquist, 2016).'),
 ('but clients sometimes hear it (Rider et al., 2019).', 'but clients sometimes hear it (Mizock & Lundquist, 2016).'),
 ('found that clients across marginalized identities reported discomfort when clinicians drew explicit attention to their multicultural competence instead of simply demonstrating it.',
  'found that lesbian, gay, bisexual, and queer clients experienced therapists’ attempts to overidentify with them, and an overemphasis on their sexual orientation, as microaggressions.'),
 ('Research on clinician behavior suggests that providers trained in population-specific competencies sometimes struggle when a client from that population does not present the expected clinical picture (Hansen et al., 2006).',
  'Clinicians can struggle when a client does not present the expected clinical picture, and transgender clients describe therapists who assume every trans client brings the same needs (Mizock & Lundquist, 2016).'),
 ('The PHQ-9 does not require a gender-identity modification to be valid (Katz-Wise et al., 2018).',
  'The PHQ-9 needs no gender-identity modification, but read item 9 with care: one large study found that the self-harm item weighs more heavily in the scores of gender minority respondents (Borgogna et al., 2021).'),
 ('described a biopsychosocial case conceptualization model for transgender clients that integrates identity-related factors without privileging them over other clinical dimensions. Their model positions',
  'described a cognitive behavioral case formulation approach that can integrate identity-related factors without privileging them over other clinical dimensions. Applied to a transgender client, it positions'),
 ('found that clinicians who received supervision specifically focused on cultural dynamics in the therapeutic relationship were better able to calibrate their application of multicultural knowledge, neither overcentering nor underattending to identity.',
  'found that when supervisors responded to cultural issues, supervisees felt supported in exploring them, with benefits for the supervisee, the supervisory relationship, and client outcomes. When supervisors ignored or dismissed those issues, the effects ran the other way.'),
 ('Singh (2018) put it plainly: resilience is not the absence of adversity, and wellness',
  'Put plainly, resilience is not the absence of adversity (Matsuno & Israel, 2018; Singh, 2018), and wellness'),
 # Chapter 7, references
 (entry('Worthington, R. L., & Dillon', 2467, 2803), ''),
 (entry('Kivlighan, D. M.', 2467, 2803), ''),
 (entry('Rider, G. N.', 2467, 2803), ''),
 (entry('Applegarth, G.', 2467, 2803), ''),
 (entry('Katz-Wise, S. L.', 2467, 2803), ''),
 (entry('Burkard, A. W., Knox', 2467, 2803), BORGOGNA + '\n' + BURKARD),
 (entry('Hansen, N. D.', 2467, 2803), DAVIS),
 ('Persons, J. B.', MIZOCK + '\nPersons, J. B.'),
 # Chapter 8
 ('(Ashley, 2019; Riggle et al., 2011)', '(Beischel et al., 2022; Riggle et al., 2011)'),
 ('(James et al., 2016; Movement Advancement Project, 2024)', '(Movement Advancement Project, 2024)'),
 ('(Stroebe & Schut, 2010). Use the diagnosis', '(Norwood, 2013; Stroebe & Schut, 1999). Use the diagnosis'),
 (LEV8, LEV8.replace('. Routledge.', '. Haworth Clinical Practice Press.')),
 (entry('Ashley, F. (2019). The misuse', 2833, 3230), ''),   # also removes Chapter 4's orphaned copy
 ('Bowlby, J. (1980)', BEISCHEL + '\nBowlby, J. (1980)'),
]
