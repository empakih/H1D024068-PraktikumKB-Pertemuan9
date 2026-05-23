import random
import matplotlib.pyplot as plt

from inisiasipopulasi import inisialisasi_populasi
from EvaluasiFitness import hitung_fitness
from selection import roulette_wheel_selection
from crossover import one_point_crossover
from mutation import swap_mutation


barang = [
    ("Barang1", 60, 10),
    ("Barang2", 100, 20),
    ("Barang3", 120, 30),
    ("Barang4", 90, 25),
    ("Barang5", 69, 11),
    ("Barang6", 70, 9),
    ("Barang7", 80, 15),
    ("Barang8", 90, 10),
    ("Barang9", 25, 3)
]


def run_ga(
    jumlah_generasi,
    jumlah_populasi,
    prob_crossover,
    prob_mutasi,
    kapasitas_tas
):
    jumlah_gen = len(barang)

    populasi = inisialisasi_populasi(
        jumlah_populasi,
        jumlah_gen
    )

    best_fitness_list = []
    avg_fitness_list = []

    best_individu = None
    best_fitness_overall = 0

    for generasi in range(jumlah_generasi):

        fitness_populasi = [
            hitung_fitness(
                individu,
                barang,
                kapasitas_tas
            )
            for individu in populasi
        ]

        best_fitness = max(fitness_populasi)
        avg_fitness = (
            sum(fitness_populasi)
            / len(fitness_populasi)
        )

        best_fitness_list.append(best_fitness)
        avg_fitness_list.append(avg_fitness)

        if best_fitness > best_fitness_overall:
            best_fitness_overall = best_fitness

            index_best = fitness_populasi.index(
                best_fitness
            )

            best_individu = populasi[index_best]

        new_populasi = []

        while len(new_populasi) < jumlah_populasi:

            parent1, _ = roulette_wheel_selection(
                populasi,
                fitness_populasi
            )

            parent2, _ = roulette_wheel_selection(
                populasi,
                fitness_populasi
            )

            if random.random() < prob_crossover:
                anak1, anak2 = one_point_crossover(
                    parent1,
                    parent2
                )
            else:
                anak1, anak2 = parent1[:], parent2[:]

            if random.random() < prob_mutasi:
                anak1 = swap_mutation(anak1)

            if random.random() < prob_mutasi:
                anak2 = swap_mutation(anak2)

            new_populasi.extend([anak1, anak2])

        populasi = new_populasi[:jumlah_populasi]

    plt.plot(best_fitness_list, label="Fitness Terbaik")
    plt.plot(avg_fitness_list, label="Fitness Rata-rata")

    plt.xlabel("Generasi")
    plt.ylabel("Fitness")
    plt.title("Grafik Genetic Algorithm")

    plt.legend()
    plt.grid(True)

    plt.show()

    selected_items = [
        barang[i][0]
        for i in range(len(best_individu))
        if best_individu[i] == 1
    ]

    selected_value = hitung_fitness(
        best_individu,
        barang,
        kapasitas_tas
    )

    selected_weight = sum([
        barang[i][2]
        for i in range(len(best_individu))
        if best_individu[i] == 1
    ])

    print("\nHasil Terbaik")
    print("Fitness:", selected_value)
    print("Total Bobot:", selected_weight)

    print("Barang Terpilih:")
    for item in selected_items:
        print("-", item)


run_ga(
    jumlah_generasi=50,
    jumlah_populasi=20,
    prob_crossover=0.5,
    prob_mutasi=0.1,
    kapasitas_tas=50
)