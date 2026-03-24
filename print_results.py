def print_results(results_dic, results_stats, model):

    print("\n\n*** Results Summary for CNN Model Architecture", model.upper(), "***")

    print("N Images:", results_stats['n_images'])
    print("N Dog Images:", results_stats['n_dogs_img'])
    print("N Not-Dog Images:", results_stats['n_notdogs_img'])

    print("\n% Correct Dogs:", results_stats['pct_correct_dogs'])
    print("% Correct Not-Dogs:", results_stats['pct_correct_notdogs'])
    print("% Correct Breed:", results_stats['pct_correct_breed'])