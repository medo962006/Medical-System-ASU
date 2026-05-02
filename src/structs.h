#ifndef STRUCTS_H
#define STRUCTS_H

#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <ctype.h>

/* ========== Constants ========== */
#define MAX_USERS      100
#define MAX_PATIENTS   100
#define MAX_TESTS       50
#define MAX_RESULTS    500
#define MAX_REQUESTS   200
#define NAME_LEN        60
#define PASS_LEN        30
#define CONTACT_LEN     50
#define TEST_NAME_LEN   60
#define CATEGORY_LEN    30
#define DATE_LEN        20
#define STATUS_LEN      20

/* ========== Enums / Roles ========== */
typedef enum {
    ROLE_PATIENT,
    ROLE_TECHNICIAN,
    ROLE_ADMIN
} Role;

/* ========== Structs ========== */

typedef struct {
    int  id;
    char username[NAME_LEN];
    char password[PASS_LEN];
    Role role;      // 0=patient, 1=technician, 2=admin
    int  active;    // 1 = active
} User;

typedef struct {
    int  id;
    char name[NAME_LEN];
    int  age;
    char gender;
    char contact[CONTACT_LEN];
    int  user_id;   // FK → User.id
    int  active;
} Patient;

typedef struct {
    int  id;
    char name[TEST_NAME_LEN];
    char category[CATEGORY_LEN];
    float normal_min;
    float normal_max;
    char unit[20];
    int  active;
} LabTest;

typedef struct {
    int  id;
    int  patient_id;    // FK
    int  test_id;       // FK
    float value;
    char date[DATE_LEN];
    int  technician_id; // FK → User.id
    int  is_abnormal;   // 0=normal, 1=abnormal
    int  active;
} TestResult;

typedef struct {
    int  id;
    int  patient_id;    // FK
    int  test_id;       // FK
    char date[DATE_LEN];
    char status[STATUS_LEN]; // "pending" or "completed"
    int  requested_by;  // FK → User.id (admin who created it)
    int  active;
} Request;

/* ========== Global Arrays (extern) ========== */
extern User     users[MAX_USERS];
extern Patient  patients[MAX_PATIENTS];
extern LabTest  lab_tests[MAX_TESTS];
extern TestResult test_results[MAX_RESULTS];
extern Request  requests[MAX_REQUESTS];

extern int user_count, patient_count, test_count, result_count, request_count;
extern int logged_in_user_id;    // 0 = not logged in

/* ========== Utility Prototypes ========== */
void   trim_newline(char *s);
void   to_lower_str(char *s);
int    get_next_id(const char *file);
float  get_float_input(const char *prompt);
int    get_int_input(const char *prompt);
void   get_string_input(const char *prompt, char *buf, int size);
void   clear_screen(void);
void   press_enter(void);
int    confirm_action(const char *msg);

/* ========== Shared Helpers ========== */
int    find_patient_by_user_id(int user_id);
int    find_test_by_name(const char *name);
int    find_test_by_id(int test_id);
int    count_abnormal_for_patient(int pid);

#endif
