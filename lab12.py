import os
import tempfile

def get_fibonacci_distribution(total_runs, num_tapes=3): # вычисление идеального распределения (Числа Фибоначчи)
    k = num_tapes - 1 # количество входных лент
    dist = [1] + [0] * (k - 1) # начальное состояние

    while sum(dist) < total_runs: # увеличение числа на лентах, пока их сумма не покроет общее число реальных серий
        max_val = max(dist)
        max_idx = dist.index(max_val)
        new_dist = [0] * k
        for i in range(k):
            if i == max_idx:
                new_dist[i] = 0
            else:
                new_dist[i] = dist[i] + max_val
        dist = new_dist
    return dist

def polyphase_merge_sort(data, num_tapes=3): # разбиение исходных данных на естественные отсортированные серии (runs)
    if not data:
        return []

    runs = []
    current_run = [data[0]]

    for x in data[1:]:
        if x >= current_run[-1]:
            current_run.append(x)
        else:
            runs.append(current_run)
            current_run = [x]
    runs.append(current_run)

    if len(runs) == 1: # если весь массив изначально оказался одной отсортированной серией
        return runs[0]

    dist = get_fibonacci_distribution(len(runs), num_tapes) # нужное число серий для каждой ленты
    empty_runs_count = sum(dist) - len(runs)  # сколько пустых серий нужно добавить до идеала
    

    with tempfile.TemporaryDirectory() as tmpdir: # временная директория для имитации внешних лент (файлов)
        tape_paths = [os.path.join(tmpdir, f"tape_{i}.txt") for i in range(num_tapes)]
        
        tapes_runs_meta = [[] for _ in range(num_tapes)] # инициализация ленты: active_tapes хранит списки длин серий (0 фиктивная серия)
        
        run_idx = 0
        for tape_idx in range(num_tapes - 1):
            with open(tape_paths[tape_idx], "w") as f:
                for _ in range(dist[tape_idx]):
                    if empty_runs_count > 0:
                        tapes_runs_meta[tape_idx].append(0)
                        empty_runs_count -= 1
                    else:
                        r = runs[run_idx]
                        run_idx += 1
                        tapes_runs_meta[tape_idx].append(len(r))
                        for val in r:
                            f.write(f"{val}\n")
        open(tape_paths[-1], "w").close() # последняя лента пуста (приемник)


        while sum(len(meta) for meta in tapes_runs_meta) > 1: # многофазное слияние
            out_idx = [i for i, meta in enumerate(tapes_runs_meta) if len(meta) == 0][0] # индекс пустой ленты  — она приемником
            in_indices = [i for i in range(num_tapes) if i != out_idx]

            merges_count = min(len(tapes_runs_meta[i]) for i in in_indices) # количество слияний на этой фазе равно минимальному числу серий среди входных лент
            
            in_files = [open(tape_paths[i], "r") for i in in_indices]
            out_file = open(tape_paths[out_idx], "w")
            
            for _ in range(merges_count): # запланированное число слияний
                current_lists = []
                total_len = 0
                for idx_pos, tape_i in enumerate(in_indices):
                    run_len = tapes_runs_meta[tape_i].pop(0) # длина первой серии из метаданных ленты
                    total_len += run_len
                    sublist = [int(in_files[idx_pos].readline().strip()) for _ in range(run_len)] # считывает из файла ровно run_len строк и превращает в числа
                    current_lists.append(sublist)
                
                # слияние нескольких отсортированных списков в один
                merged_run = []
                pointers = [0] * len(current_lists) # указатели текущих позиций внутри каждой из сливаемых серий
                while True:
                    min_val = None
                    min_list_idx = -1
                    for l_idx, lst in enumerate(current_lists):  # наименьший элемент среди текущих первых элементов всех серий
                        if pointers[l_idx] < len(lst):
                            if min_val is None or lst[pointers[l_idx]] < min_val:
                                min_val = lst[pointers[l_idx]]
                                min_list_idx = l_idx
                    if min_list_idx == -1:
                        break
                    merged_run.append(min_val)
                    pointers[min_list_idx] += 1 # сдвиг указателя в том списке, откуда взято число
                
                tapes_runs_meta[out_idx].append(total_len) # длина новой большой серии в метаданные приемника
                for val in merged_run:
                    out_file.write(f"{val}\n")

            for idx_pos, tape_i in enumerate(in_indices): # обновление содержимого входных файлов после завершения фазы
                remaining_data = in_files[idx_pos].read()
                in_files[idx_pos].close()
                with open(tape_paths[tape_i], "w") as f:
                    f.write(remaining_data) # останутся только еще не обработанные серии
            out_file.close()

        # чтение итогового результата с единственной оставшейся непустой ленты
        final_tape_idx = [i for i, meta in enumerate(tapes_runs_meta) if len(meta) == 1][0]
        with open(tape_paths[final_tape_idx], "r") as f:
            result = [int(line.strip()) for line in f if line.strip()]
            
    return result

numbers = [34, 7, 23, 32, 5, 62, 32, 12, 1, 99, 18, 45]
sorted_polyphase = polyphase_merge_sort(numbers, num_tapes=3)
print("Внешняя многофазная сортировка:", sorted_polyphase)
