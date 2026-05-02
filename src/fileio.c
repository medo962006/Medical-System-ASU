#include "structs.h"

/* Global array definitions */
User      users[MAX_USERS];
Patient   patients[MAX_PATIENTS];
LabTest   lab_tests[MAX_TESTS];
TestResult test_results[MAX_RESULTS];
Request   requests[MAX_REQUESTS];

int user_count = 0, patient_count = 0, test_count = 0;
int result_count = 0, request_count = 0;
int logged_in_user_id = 0;

/* ========== Utility ========== */
void trim_newline(char *s) {
    size_t len = strlen(s);
    while (len > 0 && (s[len-1] == '\n' || s[len-1] == '\r'))
        s[--len] = '\0';
}

void to_lower_str(char *s) {
    for (; *s; s++) *s = tolower((unsigned char)*s);
}

int get_next_id(const char *file) {
    FILE *f = fopen(file, "r");
    if (!f) return 1;
    int id, max_id = 0;
    char line[512];
    while (fgets(line, sizeof(line), f)) {
        if (sscanf(line, "%d", &id) == 1 && id > max_id)
            max_id = id;
    }
    fclose(f);
    return max_id + 1;
}

int get_int_input(const char *prompt) {
    int val;
    printf("%s", prompt);
    scanf("%d", &val);
    while (getchar() != '\n');
    return val;
}

float get_float_input(const char *prompt) {
    float val;
    printf("%s", prompt);
    scanf("%f", &val);
    while (getchar() != '\n');
    return val;
}

void get_string_input(const char *prompt, char *buf, int size) {
    printf("%s", prompt);
    if (!fgets(buf, size, stdin)) buf[0] = '\0';
    trim_newline(buf);
}

void clear_screen(void) {
#ifdef _WIN32
    system("cls");
#else
    system("clear");
#endif
}

void press_enter(void) {
    printf("\nPress Enter to continue...");
    while (getchar() != '\n');
}

int confirm_action(const char *msg) {
    char c;
    printf("%s (y/n): ", msg);
    scanf(" %c", &c);
    while (getchar() != '\n');
    return (c == 'y' || c == 'Y');
}

/* ========== Helper: find by ID ========== */
int find_patient_by_user_id(int user_id) {
    for (int i = 0; i < patient_count; i++)
        if (patients[i].active && patients[i].user_id == user_id)
            return i;
    return -1;
}

int find_test_by_id(int test_id) {
    for (int i = 0; i < test_count; i++)
        if (lab_tests[i].active && lab_tests[i].id == test_id)
            return i;
    return -1;
}

int find_test_by_name(const char *name) {
    for (int i = 0; i < test_count; i++)
        if (lab_tests[i].active && strcasecmp(lab_tests[i].name, name) == 0)
            return i;
    return -1;
}

int count_abnormal_for_patient(int pid) {
    int n = 0;
    for (int i = 0; i < result_count; i++)
        if (test_results[i].active && test_results[i].patient_id == pid && test_results[i].is_abnormal)
            n++;
    return n;
}

/* ========== Data Paths ========== */
static const char *data_dir = "data/";
static void make_path(const char *filename, char *out, int size) {
    snprintf(out, size, "%s%s", data_dir, filename);
}

/* ========== LOAD ========== */
void load_data(void) {
    char path[128];
    FILE *f;
    char line[512];

    /* --- Users --- */
    make_path("users.txt", path, sizeof(path));
    f = fopen(path, "r");
    user_count = 0;
    if (f) {
        while (fgets(line, sizeof(line), f) && user_count < MAX_USERS) {
            User *u = &users[user_count];
            if (sscanf(line, "%d,%59[^,],%29[^,],%d,%d",
                       &u->id, u->username, u->password, (int*)&u->role, &u->active) >= 5)
                user_count++;
        }
        fclose(f);
    }

    /* --- Patients --- */
    make_path("patients.txt", path, sizeof(path));
    f = fopen(path, "r");
    patient_count = 0;
    if (f) {
        while (fgets(line, sizeof(line), f) && patient_count < MAX_PATIENTS) {
            Patient *p = &patients[patient_count];
            if (sscanf(line, "%d,%59[^,],%d,%c,%49[^,],%d,%d",
                       &p->id, p->name, &p->age, &p->gender, p->contact,
                       &p->user_id, &p->active) >= 7)
                patient_count++;
        }
        fclose(f);
    }

    /* --- Lab Tests --- */
    make_path("lab_tests.txt", path, sizeof(path));
    f = fopen(path, "r");
    test_count = 0;
    if (f) {
        while (fgets(line, sizeof(line), f) && test_count < MAX_TESTS) {
            LabTest *t = &lab_tests[test_count];
            if (sscanf(line, "%d,%59[^,],%29[^,],%f,%f,%19[^,],%d",
                       &t->id, t->name, t->category, &t->normal_min,
                       &t->normal_max, t->unit, &t->active) >= 7)
                test_count++;
        }
        fclose(f);
    }

    /* --- Test Results --- */
    make_path("test_results.txt", path, sizeof(path));
    f = fopen(path, "r");
    result_count = 0;
    if (f) {
        while (fgets(line, sizeof(line), f) && result_count < MAX_RESULTS) {
            TestResult *r = &test_results[result_count];
            if (sscanf(line, "%d,%d,%d,%f,%19[^,],%d,%d,%d",
                       &r->id, &r->patient_id, &r->test_id, &r->value,
                       r->date, &r->technician_id, &r->is_abnormal, &r->active) >= 8)
                result_count++;
        }
        fclose(f);
    }

    /* --- Requests --- */
    make_path("requests.txt", path, sizeof(path));
    f = fopen(path, "r");
    request_count = 0;
    if (f) {
        while (fgets(line, sizeof(line), f) && request_count < MAX_REQUESTS) {
            Request *rq = &requests[request_count];
            if (sscanf(line, "%d,%d,%d,%19[^,],%19[^,],%d,%d",
                       &rq->id, &rq->patient_id, &rq->test_id, rq->date,
                       rq->status, &rq->requested_by, &rq->active) >= 7)
                request_count++;
        }
        fclose(f);
    }
}

/* ========== SAVE ========== */
void save_users(void) {
    char path[128];
    make_path("users.txt", path, sizeof(path));
    FILE *f = fopen(path, "w");
    if (!f) { printf("Error: cannot write %s\n", path); return; }
    for (int i = 0; i < user_count; i++)
        fprintf(f, "%d,%s,%s,%d,%d\n",
                users[i].id, users[i].username, users[i].password,
                users[i].role, users[i].active);
    fclose(f);
}

void save_patients(void) {
    char path[128];
    make_path("patients.txt", path, sizeof(path));
    FILE *f = fopen(path, "w");
    if (!f) { printf("Error: cannot write %s\n", path); return; }
    for (int i = 0; i < patient_count; i++)
        fprintf(f, "%d,%s,%d,%c,%s,%d,%d\n",
                patients[i].id, patients[i].name, patients[i].age,
                patients[i].gender, patients[i].contact,
                patients[i].user_id, patients[i].active);
    fclose(f);
}

void save_lab_tests(void) {
    char path[128];
    make_path("lab_tests.txt", path, sizeof(path));
    FILE *f = fopen(path, "w");
    if (!f) { printf("Error: cannot write %s\n", path); return; }
    for (int i = 0; i < test_count; i++)
        fprintf(f, "%d,%s,%s,%.2f,%.2f,%s,%d\n",
                lab_tests[i].id, lab_tests[i].name, lab_tests[i].category,
                lab_tests[i].normal_min, lab_tests[i].normal_max,
                lab_tests[i].unit, lab_tests[i].active);
    fclose(f);
}

void save_test_results(void) {
    char path[128];
    make_path("test_results.txt", path, sizeof(path));
    FILE *f = fopen(path, "w");
    if (!f) { printf("Error: cannot write %s\n", path); return; }
    for (int i = 0; i < result_count; i++)
        fprintf(f, "%d,%d,%d,%.2f,%s,%d,%d,%d\n",
                test_results[i].id, test_results[i].patient_id,
                test_results[i].test_id, test_results[i].value,
                test_results[i].date, test_results[i].technician_id,
                test_results[i].is_abnormal, test_results[i].active);
    fclose(f);
}

void save_requests(void) {
    char path[128];
    make_path("requests.txt", path, sizeof(path));
    FILE *f = fopen(path, "w");
    if (!f) { printf("Error: cannot write %s\n", path); return; }
    for (int i = 0; i < request_count; i++)
        fprintf(f, "%d,%d,%d,%s,%s,%d,%d\n",
                requests[i].id, requests[i].patient_id, requests[i].test_id,
                requests[i].date, requests[i].status,
                requests[i].requested_by, requests[i].active);
    fclose(f);
}

void save_all(void) {
    save_users();
    save_patients();
    save_lab_tests();
    save_test_results();
    save_requests();
}
