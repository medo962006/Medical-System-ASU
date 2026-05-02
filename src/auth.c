#include "structs.h"

/* Forward declarations of save/load from fileio */
extern void save_users(void);
extern void save_patients(void);
extern int get_next_id(const char *file);

/* ========== Sign Up ========== */
void signup(void) {
    clear_screen();
    printf("╔══════════════════════════════════╗\n");
    printf("║        CREATE NEW ACCOUNT         ║\n");
    printf("╚══════════════════════════════════╝\n\n");

    if (user_count >= MAX_USERS) {
        printf("System full! Cannot create more accounts.\n");
        press_enter();
        return;
    }

    User u;
    u.id = get_next_id("data/users.txt");
    get_string_input("Enter username: ", u.username, NAME_LEN);

    /* Check duplicate username */
    for (int i = 0; i < user_count; i++) {
        if (users[i].active && strcasecmp(users[i].username, u.username) == 0) {
            printf("Username already taken! Please try another.\n");
            press_enter();
            return;
        }
    }

    get_string_input("Enter password: ", u.password, PASS_LEN);

    printf("\nSelect role:\n  1. Patient\n  2. Lab Technician\n  3. Admin\n");
    int role_choice = get_int_input("Choice: ");
    while (role_choice < 1 || role_choice > 3) {
        printf("Invalid choice. Enter 1-3: ");
        role_choice = get_int_input("");
    }
    u.role = (Role)(role_choice - 1);
    u.active = 1;

    users[user_count++] = u;
    save_users();

    printf("\nAccount created successfully! (User ID: %d)\n", u.id);

    /* If patient, also create patient profile */
    if (u.role == ROLE_PATIENT) {
        if (patient_count >= MAX_PATIENTS) {
            printf("Warning: patient slots full. Profile not created.\n");
            press_enter();
            return;
        }
        Patient p;
        p.id = get_next_id("data/patients.txt");
        p.user_id = u.id;
        get_string_input("Enter full name: ", p.name, NAME_LEN);
        p.age = get_int_input("Enter age: ");
        printf("Enter gender (M/F): ");
        scanf(" %c", &p.gender);
        while (getchar() != '\n');
        get_string_input("Enter contact info (phone/email): ", p.contact, CONTACT_LEN);
        p.active = 1;

        patients[patient_count++] = p;
        save_patients();
        printf("Patient profile created! (Patient ID: %d)\n", p.id);
    }

    press_enter();
}

/* ========== Login ========== */
int login(void) {
    clear_screen();
    printf("╔══════════════════════════════════╗\n");
    printf("║            LOGIN                  ║\n");
    printf("╚══════════════════════════════════╝\n\n");

    char username[NAME_LEN], password[PASS_LEN];
    get_string_input("Username: ", username, NAME_LEN);
    get_string_input("Password: ", password, PASS_LEN);

    for (int i = 0; i < user_count; i++) {
        if (users[i].active && strcmp(users[i].username, username) == 0
            && strcmp(users[i].password, password) == 0) {
            logged_in_user_id = users[i].id;
            printf("\n Login successful! Welcome, %s.\n", users[i].username);
            press_enter();
            return users[i].role;  // return role
        }
    }

    printf("\n Invalid username or password.\n");
    press_enter();
    return -1;
}

/* ========== Logout ========== */
void logout(void) {
    logged_in_user_id = 0;
    printf("Logged out successfully.\n");
    press_enter();
}

/* ========== Get current user (returns index or -1) ========== */
int get_current_user_idx(void) {
    for (int i = 0; i < user_count; i++)
        if (users[i].active && users[i].id == logged_in_user_id)
            return i;
    return -1;
}
