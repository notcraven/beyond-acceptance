"""Chapter 10 citation fixes (December 4, 2026). R = list of (find, replace)."""
CHESO = 'Cheso, D., Zagefka, H., & Bjornsdottir, R. T. (2024). Exploring the relations among knowledge, contact, and transgender prejudice. Sex Roles, 90(10), 1464–1482. https://doi.org/10.1007/s11199-024-01513-x'
DIERCKX16 = 'Dierckx, M., Motmans, J., Mortelmans, D., & T’Sjoen, G. (2016). Families in transition: A literature review. International Review of Psychiatry, 28(1), 36–43. https://doi.org/10.3109/09540261.2015.1102716'
DIERCKX17 = 'Dierckx, M., Mortelmans, D., Motmans, J., & T’Sjoen, G. (2017). Resilience in families in transition: What happens when a parent is transgender? Family Relations, 66(3), 399–411. https://doi.org/10.1111/fare.12282'
THORNTON = 'Thornton, S. M., Edalatpour, A., & Gast, K. M. (2024). A systematic review of patient regret after surgery—A common phenomenon in many specialties but rare within gender-affirmation surgery. The American Journal of Surgery, 234, 68–73. https://doi.org/10.1016/j.amjsurg.2024.04.021'
WIEPJES = 'Wiepjes, C. M., Nota, N. M., de Blok, C. J. M., Klaver, M., de Vries, A. L. C., Wensing-Kruger, S. A., de Jongh, R. T., Bouman, M.-B., Steensma, T. D., Cohen-Kettenis, P., Gooren, L. J. G., Kreukels, B. P. C., & den Heijer, M. (2018). The Amsterdam Cohort of Gender Dysphoria Study (1972–2015): Trends in prevalence, treatment, and regrets. The Journal of Sexual Medicine, 15(4), 582–590. https://doi.org/10.1016/j.jsxm.2018.01.016'
DECUY = 'De Cuypere, G., & Vercruysse, H. (2009). Eligibility and readiness criteria for sex reassignment surgery: Recommendations for revision of the WPATH Standards of Care. International Journal of Transgenderism, 11(3), 194–205. https://doi.org/10.1080/15532730903383781'
R = [
 ('no problem for the system to manage (Brill & Pepper, 2008)', 'no problem for the system to manage (Dierckx et al., 2017; Lev, 2004)'),
 ('more capacity for adjustment (Brill & Pepper, 2008)', 'more capacity for adjustment (Cheso et al., 2024)'),
 ('(Bustos et al., 2021; De Cuypere & Vercruysse, 2009)', '(Bustos et al., 2021; Thornton et al., 2024; Wiepjes et al., 2018)'),
 ('the parent’s love is unchanged (Brill & Pepper, 2008)', 'the parent’s love is unchanged (Dierckx et al., 2016, 2017)'),
 ('may not want to bring to their parent (Brill & Pepper, 2008)', 'may not want to bring to their parent (Dierckx et al., 2016)'),
 ('Coolhart, D., Ritenour', CHESO + '\nCoolhart, D., Ritenour'),  # lands after Coleman; one place out of order
 (DECUY, DIERCKX16 + '\n' + DIERCKX17),
 ('Weston, K. (1991)', THORNTON + '\nWeston, K. (1991)'),  # lands after Wahlig; one place out of order
 ('Zamboni, B. D. (2006)', WIEPJES + '\nZamboni, B. D. (2006)'),
]
