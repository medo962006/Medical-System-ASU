#include "structs.h"

extern void save_test_results(void);
extern void save_requests(void);
extern int get_next_id(const char *file);

/* ========== View Pending Requests ========== */
void tech_view_pending(void) {
    clear_screen();
    printf("╔══════════════════════════════════╗\n");
    printf("║      PENDING TEST REQUESTS        ║\n");
    printf("╚══════════════════════════════════╝\n\n");

    int found = 0;
    printf("%-6s %-25s %-30s %-15s\n",
           "Req ID", "Patient Name", "Test Name", "Request Date");
    printf("------ ------------------------- ------------------------------ ---------------\n");

    for (int i = 0; i < request_count; i++) {
        if (!requests[i].active || strcmp(requests[i].status, "pending") != 0)
            continue;

        /* Find patient name */
        char pname[NAME_LEN] = "Unknown";
        for (int j = 0; j < patient_count; j++) {
            if (patients[j].active && patients[j].id == requests[i].patient_id) {
                strcpy(pname, patients[j].name);
                break;
            }
        }

        /* Find test name */
        int t_idx = find_test_by_id(requests[i].test_id);
        char *tname = (t_idx != -1) ? lab_tests[t_idx].name : "Unknown";

        printf("%-6d %-25s %-30s %-15s\n",
               requests[i].id, pname, tname, requests[i].date);
        found = 1;
    }

    if (!found)
        printf("\n  No pending requests.\n");
    press_enter();
}

/* ========== Enter Test Result ========== */
void tech_enter_result(void) {
    clear_screen();
    printf("╔══════════════════════════════════╗\n");
    printf("║       ENTER TEST RESULT           ║\n");
    printf("╚══════════════════════════════════╝\n\n");

    /* Show pending requests */
 
    printf("%-6s %-25s %-30s %-15s\n",
           "Req ID", "Patient Name", "Test Name", "Date");
    printf("------ ------------------------- ------------------------------ ---------------\n");

    for (int i = 0; i < request_count; i++) {
        if (!requests[i].active || strcmp(requests[i].status, "pending") != 0)
            continue;
        char pname[NAME_LEN] = "Unknown";
        for (int j = 0; j < patient_count; j++) {
            if (patients[j].active && patients[j].id == requests[i].patient_id) {
                strcpy(pname, patients[j].name);
                break;
            }
        }
        int t_idx = find_test_by_id(requests[i].test_id);
        char *tname = (t_idx != -1) ? lab_tests[t_idx].name : "Unknown";
        printf("%-6d %-25s %-30s %-15s\n",
               requests[i].id, pname, tname, requests[i].date);
    }

    int found = 0;
    for (int i = 0; i < request_count; i++) {
        if (requests[i].active && strcmp(requests[i].status, "pending") == 0) {
            found = 1;
            break;
        }
    }

    if (!found) {
        printf("\n  No pending requests to process.\n");
        press_enter();
        return;
    }

    int req_id = get_int_input("\nEnter Request ID to process: ");
    int req_idx = -1;
    for (int i = 0; i < request_count; i++) {
        if (requests[i].active && requests[i].id == req_id) {
            req_idx = i;
            break;
        }
    }
    if (req_idx == -1) {
        printf("Invalid Request ID.\n");
        press_enter();
        return;
    }

    Request *rq = &requests[req_idx];

    if (result_count >= MAX_RESULTS) {
        printf("Results storage full!\n");
        press_enter();
        return;
    }

    /* Get result value */
    int t_idx = find_test_by_id(rq->test_id);
    if (t_idx == -1) {
        printf("Test not found in database!\n");
        press_enter();
        return;
    }

    printf("\nTest: %s\n", lab_tests[t_idx].name);
    printf("Normal range: %.2f - %.2f %s\n",
           lab_tests[t_idx].normal_min, lab_tests[t_idx].normal_max,
           lab_tests[t_idx].unit);

    TestResult res;
    res.id = get_next_id("data/test_results.txt");
    res.patient_id = rq->patient_id;
    res.test_id = rq->test_id;
    res.value = get_float_input("Enter result value: ");
    res.technician_id = logged_in_user_id;
    res.active = 1;

    /* Auto-detect abnormal */
    res.is_abnormal = (res.value < lab_tests[t_idx].normal_min ||
                       res.value > lab_tests[t_idx].normal_max) ? 1 : 0;

    /* Get current date */
    time_t now = time(NULL);
    struct tm *tm_info = localtime(&now);
    strftime(res.date, DATE_LEN, "%Y-%m-%d", tm_info);

    test_results[result_count++] = res;

    /* Mark request as completed */
    strcpy(rq->status, "completed");

    save_test_results();
    save_requests();

    printf("\n Result recorded! Status: %s\n",
           res.is_abnormal ? "ABNORMAL (flagged)" : "Normal");
    if (res.is_abnormal)
        printf("  Value %.2f is outside the normal range (%.2f-%.2f %s)\n",
               res.value, lab_tests[t_idx].normal_min, lab_tests[t_idx].normal_max,
               lab_tests[t_idx].unit);
    press_enter();
}
