#include "structs.h"

extern void save_lab_tests(void);
extern void save_requests(void);
extern int get_next_id(const char *file);

/* ========== Add Lab Test ========== */
void admin_add_test(void) {
    clear_screen();
    printf("╔══════════════════════════════════╗\n");
    printf("║        ADD NEW LAB TEST           ║\n");
    printf("╚══════════════════════════════════╝\n\n");

    if (test_count >= MAX_TESTS) {
        printf("Test database full!\n");
        press_enter();
        return;
    }

    LabTest t;
    t.id = get_next_id("data/lab_tests.txt");
    t.active = 1;

    /* Check for duplicate name */
    char name[TEST_NAME_LEN];
    get_string_input("Test name: ", name, TEST_NAME_LEN);
    if (find_test_by_name(name) != -1) {
        printf("A test with this name already exists!\n");
        press_enter();
        return;
    }
    strcpy(t.name, name);

    get_string_input("Category (e.g. Blood,Urine,Imaging): ", t.category, CATEGORY_LEN);
    t.normal_min = get_float_input("Normal range - minimum value: ");
    t.normal_max = get_float_input("Normal range - maximum value: ");
    while (t.normal_max <= t.normal_min) {
        printf("Max must be greater than min! Enter again: ");
        t.normal_max = get_float_input("");
    }
    get_string_input("Unit (e.g. mg/dL, U/L): ", t.unit, 20);

    lab_tests[test_count++] = t;
    save_lab_tests();

    printf("\n✓ Lab test '%s' added successfully! (ID: %d)\n", t.name, t.id);
    press_enter();
}

/* ========== Create New Request ========== */
void admin_create_request(void) {
    clear_screen();
    printf("╔══════════════════════════════════╗\n");
    printf("║     CREATE TEST REQUEST           ║\n");
    printf("╚══════════════════════════════════╝\n\n");

    if (request_count >= MAX_REQUESTS) {
        printf("Requests storage full!\n");
        press_enter();
        return;
    }

    /* Show registered patients */
    printf("── Registered Patients ──\n");
    printf("%-6s %-25s %-4s %-6s\n", "ID", "Name", "Age", "Gender");
    printf("------ ------------------------- ---- ------\n");
    for (int i = 0; i < patient_count; i++) {
        if (!patients[i].active) continue;
        printf("%-6d %-25s %-4d %-6c\n",
               patients[i].id, patients[i].name, patients[i].age, patients[i].gender);
    }

    int pid = get_int_input("\nEnter Patient ID: ");
    /* Validate patient exists */
    int p_found = 0;
    for (int i = 0; i < patient_count; i++) {
        if (patients[i].active && patients[i].id == pid) {
            p_found = 1;
            break;
        }
    }
    if (!p_found) {
        printf("Patient not found!\n");
        press_enter();
        return;
    }

    /* Show available tests */
    printf("\n── Available Lab Tests ──\n");
    printf("%-6s %-30s %-20s %s\n", "ID", "Test Name", "Category", "Normal Range");
    printf("------ ------------------------------ -------------------- -----------------\n");
    for (int i = 0; i < test_count; i++) {
        if (!lab_tests[i].active) continue;
        printf("%-6d %-30s %-20s %.1f - %.1f %s\n",
               lab_tests[i].id, lab_tests[i].name, lab_tests[i].category,
               lab_tests[i].normal_min, lab_tests[i].normal_max, lab_tests[i].unit);
    }

    int tid = get_int_input("\nEnter Test ID: ");
    int t_found = 0;
    for (int i = 0; i < test_count; i++) {
        if (lab_tests[i].active && lab_tests[i].id == tid) {
            t_found = 1;
            break;
        }
    }
    if (!t_found) {
        printf("Test not found!\n");
        press_enter();
        return;
    }

    Request rq;
    rq.id = get_next_id("data/requests.txt");
    rq.patient_id = pid;
    rq.test_id = tid;
    rq.requested_by = logged_in_user_id;
    rq.active = 1;
    strcpy(rq.status, "pending");

    time_t now = time(NULL);
    struct tm *tm_info = localtime(&now);
    strftime(rq.date, DATE_LEN, "%Y-%m-%d", tm_info);

    requests[request_count++] = rq;
    save_requests();

    printf("\n✓ Request #%d created successfully!\n", rq.id);
    press_enter();
}

/* ========== View Reports ========== */
void admin_view_reports(void) {
    clear_screen();
    printf("╔══════════════════════════════════╗\n");
    printf("║          SYSTEM REPORTS           ║\n");
    printf("╚══════════════════════════════════╝\n\n");

    /* Summary statistics */
    int active_patients = 0, total_results = 0, abnormal_count = 0;
    int pending_req = 0, completed_req = 0;

    for (int i = 0; i < patient_count; i++)
        if (patients[i].active) active_patients++;
    for (int i = 0; i < result_count; i++) {
        if (!test_results[i].active) continue;
        total_results++;
        if (test_results[i].is_abnormal) abnormal_count++;
    }
    for (int i = 0; i < request_count; i++) {
        if (!requests[i].active) continue;
        if (strcmp(requests[i].status, "pending") == 0) pending_req++;
        else completed_req++;
    }

    printf("── System Overview ──\n");
    printf("  Active patients  : %d\n", active_patients);
    printf("  Lab tests on file: %d\n", test_count);
    printf("  Total results    : %d\n", total_results);
    printf("  Abnormal results : %d (%.1f%%)\n",
           abnormal_count,
           total_results > 0 ? (100.0 * abnormal_count / total_results) : 0.0);
    printf("  Pending requests : %d\n", pending_req);
    printf("  Completed reqs   : %d\n\n", completed_req);

    /* Per-patient summary */
    printf("── Per-Patient Summary ──\n");
    printf("%-6s %-25s %-10s %-10s\n", "ID", "Name", "Results", "Abnormal");
    printf("------ ------------------------- ---------- ----------\n");
    for (int i = 0; i < patient_count; i++) {
        if (!patients[i].active) continue;
        int r_count = 0, a_count = 0;
        for (int j = 0; j < result_count; j++) {
            if (!test_results[j].active || test_results[j].patient_id != patients[i].id) continue;
            r_count++;
            if (test_results[j].is_abnormal) a_count++;
        }
        if (r_count > 0 || a_count > 0)
            printf("%-6d %-25s %-10d %-10d\n",
                   patients[i].id, patients[i].name, r_count, a_count);
    }

    /* Most requested tests */
    printf("\n── Most Requested Tests ──\n");
    printf("%-30s %-10s\n", "Test", "Requests");
    printf("------------------------------ ----------\n");
    for (int i = 0; i < test_count; i++) {
        if (!lab_tests[i].active) continue;
        int count = 0;
        for (int j = 0; j < request_count; j++) {
            if (requests[j].active && requests[j].test_id == lab_tests[i].id)
                count++;
        }
        if (count > 0)
            printf("%-30s %-10d\n", lab_tests[i].name, count);
    }

    press_enter();
}

/* ========== List All Lab Tests ========== */
void admin_list_tests(void) {
    clear_screen();
    printf("╔══════════════════════════════════╗\n");
    printf("║        ALL LAB TESTS              ║\n");
    printf("╚══════════════════════════════════╝\n\n");

    printf("%-5s %-30s %-15s %-6s %-20s\n",
           "ID", "Test Name", "Category", "Range", "Unit");
    printf("----- ------------------------------ --------------- ------ --------------------\n");
    for (int i = 0; i < test_count; i++) {
        if (!lab_tests[i].active) continue;
        printf("%-5d %-30s %-15s %.1f-%.1f %-20s\n",
               lab_tests[i].id, lab_tests[i].name, lab_tests[i].category,
               lab_tests[i].normal_min, lab_tests[i].normal_max, lab_tests[i].unit);
    }
    press_enter();
}
