#include "structs.h"

extern void save_patients(void);
extern int get_next_id(const char *file);
extern int get_current_user_idx(void);

/* ========== Edit Patient Info ========== */
void patient_edit_info(void) {
    clear_screen();
    printf("╔══════════════════════════════════╗\n");
    printf("║        EDIT PROFILE               ║\n");
    printf("╚══════════════════════════════════╝\n\n");

    int p_idx = find_patient_by_user_id(logged_in_user_id);
    if (p_idx == -1) {
        printf("No patient profile found for your account.\n");
        press_enter();
        return;
    }

    Patient *p = &patients[p_idx];
    printf("Current info:\n");
    printf("  Name   : %s\n", p->name);
    printf("  Age    : %d\n", p->age);
    printf("  Gender : %c\n", p->gender);
    printf("  Contact: %s\n\n", p->contact);

    printf("Leave blank to keep current value.\n");

    char buf[NAME_LEN];
    get_string_input("New name: ", buf, NAME_LEN);
    if (strlen(buf) > 0) strcpy(p->name, buf);

    int new_age = get_int_input("New age (0 to keep): ");
    if (new_age > 0) p->age = new_age;

    printf("New gender (M/F, or space to keep): ");
    char g;
    scanf(" %c", &g);
    while (getchar() != '\n');
    if (g == 'M' || g == 'F' || g == 'm' || g == 'f')
        p->gender = toupper((unsigned char)g);

    get_string_input("New contact: ", buf, CONTACT_LEN);
    if (strlen(buf) > 0) strcpy(p->contact, buf);

    save_patients();
    printf("\n Profile updated successfully!\n");
    press_enter();
}

/* ========== View Test Results ========== */
void patient_view_results(void) {
    clear_screen();
    printf("╔══════════════════════════════════╗\n");
    printf("║        YOUR TEST RESULTS          ║\n");
    printf("╚══════════════════════════════════╝\n\n");

    int p_idx = find_patient_by_user_id(logged_in_user_id);
    if (p_idx == -1) {
        printf("No patient profile linked.\n");
        press_enter();
        return;
    }
    int pid = patients[p_idx].id;

    int found = 0;
    printf("%-4s %-30s %-10s %-12s %s\n", "ID", "Test Name", "Value", "Date", "Status");
    printf("---- ------------------------------ ---------- ------------ ------------\n");

    for (int i = 0; i < result_count; i++) {
        if (!test_results[i].active || test_results[i].patient_id != pid)
            continue;
        int t_idx = find_test_by_id(test_results[i].test_id);
        char *tname = (t_idx != -1) ? lab_tests[t_idx].name : "Unknown";
        printf("%-4d %-30s %-10.2f %-12s %s\n",
               test_results[i].id, tname, test_results[i].value,
               test_results[i].date,
               test_results[i].is_abnormal ? "⚠ ABNORMAL" : "✓ Normal");
        found = 1;
    }

    if (!found)
        printf("\nNo test results available.\n");
    press_enter();
}

/* ========== View Abnormal Results ========== */
void patient_view_abnormal(void) {
    clear_screen();
    printf("╔══════════════════════════════════╗\n");
    printf("║      ABNORMAL TEST RESULTS        ║\n");
    printf("╚══════════════════════════════════╝\n\n");

    int p_idx = find_patient_by_user_id(logged_in_user_id);
    if (p_idx == -1) {
        printf("No patient profile linked.\n");
        press_enter();
        return;
    }
    int pid = patients[p_idx].id;

    int found = 0;
    printf("%-4s %-30s %-10s %-10s %-10s %s\n",
           "ID", "Test Name", "Your Value", "Normal Range", "Unit", "Date");
    printf("---- ------------------------------ ---------- ---------- ---------- ------------\n");

    for (int i = 0; i < result_count; i++) {
        if (!test_results[i].active || test_results[i].patient_id != pid)
            continue;
        if (!test_results[i].is_abnormal)
            continue;

        int t_idx = find_test_by_id(test_results[i].test_id);
        if (t_idx == -1) continue;

        printf("%-4d %-30s %-10.2f %-4.1f-%-4.1f %-10s %s\n",
               test_results[i].id, lab_tests[t_idx].name,
               test_results[i].value,
               lab_tests[t_idx].normal_min,
               lab_tests[t_idx].normal_max,
               lab_tests[t_idx].unit,
               test_results[i].date);
        found = 1;
    }

    if (!found)
        printf("\n No abnormal results found. You're healthy!\n");
    press_enter();
}
