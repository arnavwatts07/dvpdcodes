#include <iostream>
#include <fstream>
#include <string>
#include <stdexcept>
using namespace std;
class Person {
protected:
    int id;
    string name;
public:
    Person(int i, string n) {
        id = i;
        name = n;
        cout << "Person Constructor\n";
    }
    ~Person() {
        cout << "Person Destructor\n";
    }
};
class Patient : public Person {
    int age, days;
    double charge;
public:
    Patient(int i, string n, int a, int d, double c)
        : Person(i, n) {
        if (d <= 0)
            throw invalid_argument("Days must be greater than zero");
        if (c < 0)
            throw invalid_argument("Negative room charge");
        age = a;
        days = d;
        charge = c;
        cout << "Patient Constructor\n";
    }
    ~Patient() {
        cout << "Patient Destructor\n";
    }
    double bill() const {
        return days * charge;
    }
    double operator+(const Patient &p) const {
        return bill() + p.bill();
    }
    friend void compare(Patient p1, Patient p2);
    void display() const {
        cout << id << " " << name << " " << age
             << " " << days << " " << bill() << endl;
    }
    void save() {
        ofstream fout("patients.txt", ios::app);
        fout << id << " " << name << " " << age
             << " " << days << " " << bill() << endl;
        fout.close();
    }
};
void compare(Patient p1, Patient p2) {
    if (p1.bill() > p2.bill())
        cout << p1.name << " has higher bill\n";
    else if (p2.bill() > p1.bill())
        cout << p2.name << " has higher bill\n";
    else
        cout << "Both bills are equal\n";
}
void displayFile() {
    ifstream fin("patients.txt");
    string line;

    while (getline(fin, line))
        cout << line << endl;

    fin.close();
}
void searchPatient(int searchID) {
    ifstream fin("patients.txt");
    int i, a, d;
    double b;
    string n;
    bool found = false;
    while (fin >> i >> n >> a >> d >> b) {
        if (i == searchID) {
            cout << "Patient Found:\n";
            cout << i << " " << n << " " << a
                 << " " << d << " " << b << endl;
            found = true;
            break;
        }
    }
    if (!found)
        cout << "Patient not found\n";
    fin.close();
}
int main() {
    try {
        int id, age, days;
        double charge;
        string name;
        cout << "Enter Patient 1 (ID Name Age Days Charge): ";
        cin >> id >> name >> age >> days >> charge;
        Patient p1(id, name, age, days, charge);
        cout << "Enter Patient 2 (ID Name Age Days Charge): ";
        cin >> id >> name >> age >> days >> charge;
        Patient p2(id, name, age, days, charge);
        cout << "\nPatient Details:\n";
        p1.display();
        p2.display();
        cout << "\nCombined Room Charges: " << p1 + p2 << endl;
        compare(p1, p2);
        p1.save();
        p2.save();
        cout << "\nAll Patient Records:\n";
        displayFile();
        int searchID;
        cout << "\nEnter ID to search: ";
        cin >> searchID;

        searchPatient(searchID);
    }
    catch (const exception &e) {
        cout << "Exception: " << e.what() << endl;
    }
    return 0;
}
