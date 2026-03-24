import os
import time
from classifier import classifier
from get_input_args import get_input_args

from print_results import print_results

def get_pet_labels(image_dir):
    results_dic = {}
    filenames = os.listdir(image_dir)

    for filename in filenames:
        if filename.startswith("."):
            continue

        label = ' '.join(filename.lower().split('_')[:-1])
        results_dic[filename] = [label]

    return results_dic


def classify_images(image_dir, results_dic, model):
    for filename in results_dic:
        path = image_dir + filename
        classifier_label = classifier(path, model)

        results_dic[filename].append(classifier_label)


def adjust_results(results_dic):
    for key in results_dic:
        real = results_dic[key][0]
        predicted = results_dic[key][1]

        if real in predicted:
            results_dic[key].append(1)
        else:
            results_dic[key].append(0)


def load_dog_names(file):
    dog_names = set()
    with open(file, "r") as f:
        for line in f:
            dog_names.add(line.strip())
    return dog_names



def calculate_stats(results_dic, dog_names):
    stats = {
        "n_images": len(results_dic),
        "n_dogs_img": 0,
        "n_notdogs_img": 0,
        "n_correct_dogs": 0,
        "n_correct_notdogs": 0,
        "n_correct_breed": 0
    }

    for key in results_dic:
        real = results_dic[key][0]
        predicted = results_dic[key][1]

        real_is_dog = real in dog_names
        pred_is_dog = any(name in predicted.lower() for name in dog_names)

        if real_is_dog:
            stats["n_dogs_img"] += 1
        else:
            stats["n_notdogs_img"] += 1

        if real_is_dog and pred_is_dog:
            stats["n_correct_dogs"] += 1

        if not real_is_dog and not pred_is_dog:
            stats["n_correct_notdogs"] += 1
        
        if real_is_dog and pred_is_dog:
             if real in predicted.lower():
                  stats["n_correct_breed"] += 1


   

    stats["pct_correct_dogs"] = (stats["n_correct_dogs"] / stats["n_dogs_img"] * 100
                             if stats["n_dogs_img"] > 0 else 0)

    stats["pct_correct_notdogs"] = (stats["n_correct_notdogs"] / stats["n_notdogs_img"] * 100
                                if stats["n_notdogs_img"] > 0 else 0)
    stats["pct_correct_breed"] = (stats["n_correct_breed"] / stats["n_dogs_img"] * 100
                              if stats["n_dogs_img"] > 0 else 0)

    return stats


def main():
    # image_dir = "pet_images/"
    # model = "resnet"   #  alexnet / resnet / vgg
    in_arg = get_input_args()

    image_dir = in_arg.dir
    model = in_arg.arch
    dogfile = in_arg.dogfile
    start = time.time()

    results_dic = get_pet_labels(image_dir)
    classify_images(image_dir, results_dic, model)
    adjust_results(results_dic)

    dog_names = load_dog_names("dognames.txt")
    stats = calculate_stats(results_dic, dog_names)

    end = time.time()

    print_results(results_dic, stats, model)
    print("\nTime:", end - start)


if __name__ == "__main__":
    main()