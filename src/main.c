#include "structs.h"

/* ========== Forward declarations ========== */
int  login(void);
void signup(void);
void logout(void);

void patient_edit_info(void);
void patient_view_results(void);
void patient_view_abnormal(void);

void tech_view_pending(void);
void tech_enter_result(void);

void admin_add_test(void);
void admin_create_request(void);
void admin_view_reports(void);
void admin_list_tests(void);

void load_data(void);
void save_all(void);

/* ========== Role-based menus ========== */

void patient_menu(void) {
    int choice;
    do {
        clear_screen();
        printf("╔══════════════════════════════════╗\n");
        printf("║        PATIENT DASHBOARD          ║\n");
        printf("╚══════════════════════════════════╝\n\n");
        printf("  1. Edit My Profile\n");
        printf("  2. View Test Results\n");
        printf("  3. View Abnormal Results\n");
        printf("  4. Logout\n\n");
        choice = get_int_input("Choice: ");

        switch (choice) {
            case 1: patient_edit_info();   break;
            case 2: patient_view_results(); break;
            case 3: patient_view_abnormal(); break;
            case 4: logout(); return;
            default: printf("Invalid choice!\n"); press_enter();
        }
    } while (1);
}

void technician_menu(void) {
    int choice;
    do {
        clear_screen();
        printf("╔══════════════════════════════════╗\n");
        printf("║    LAB TECHNICIAN DASHBOARD       ║\n");
        printf("╚══════════════════════════════════╝\n\n");
        printf("  1. View Pending Requests\n");
        printf("  2. Enter Test Result\n");
        printf("  3. Logout\n\n");
        choice = get_int_input("Choice: ");

        switch (choice) {
            case 1: tech_view_pending(); break;
            case 2: tech_enter_result(); break;
            case 3: logout(); return;
            default: printf("Invalid choice!\n"); press_enter();
        }
    } while (1);
}

void admin_menu(void) {
    int choice;
    do {
        clear_screen();
        printf("╔══════════════════════════════════╗\n");
        printf("║       ADMIN DASHBOARD             ║\n");
        printf("╚══════════════════════════════════╝\n\n");
        printf("  1. Add New Lab Test\n");
        printf("  2. List All Lab Tests\n");
        printf("  3. Create Test Request\n");
        printf("  4. View System Reports\n");
        printf("  5. Logout\n\n");
        choice = get_int_input("Choice: ");

        switch (choice) {
            case 1: admin_add_test();       break;
            case 2: admin_list_tests();     break;
            case 3: admin_create_request(); break;
            case 4: admin_view_reports();   break;
            case 5: logout(); return;
            default: printf("Invalid choice!\n"); press_enter();
        }
    } while (1);
}

/* ========== Main Menu ========== */
void main_menu(void) {
    int choice;
    do {
        clear_screen();
        printf("╔══════════════════════════════════╗\n");
        printf("║     MEDICAL LAB SYSTEM            ║\n");
        printf("║         v1.0                      ║\n");
        printf("╚══════════════════════════════════╝\n\n");
        printf("  1. Login\n");
        printf("  2. Sign Up\n");
        printf("  0. Exit\n\n");
        choice = get_int_input("Choice: ");

        switch (choice) {
            case 1: {
                int role = login();
                if (role == ROLE_PATIENT)      patient_menu();
                else if (role == ROLE_TECHNICIAN) technician_menu();
                else if (role == ROLE_ADMIN)   admin_menu();
                break;
            }
            case 2: signup(); break;
            case 0:
                printf("\nSaving data... ");
                save_all();
                printf("Done. Goodbye!\n");
                return;
            default:
                printf("Invalid choice!\n");
                press_enter();
        }
    } while (1);
}

/* ========== Entry Point ========== */
int main(void) {
    load_data();
    main_menu();
    return 0;
}
