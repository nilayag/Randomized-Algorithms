#include <iostream>
#include <boost/multiprecision/cpp_int.hpp>
#include <boost/random.hpp>
#include <chrono>
#include <iomanip>

using namespace std;
using namespace boost::multiprecision;
using namespace std::chrono;

const int FIXED_K = 40;

// modular exponentiation: (base^exp) % mod
cpp_int power(cpp_int base, cpp_int exp, const cpp_int &mod)
{
    cpp_int res = 1;
    base %= mod;
    while (exp > 0)
    {
        if (exp % 2 == 1)
            res = (res * base) % mod;
        base = (base * base) % mod;
        exp /= 2;
    }
    return res;
}

bool is_witness(const cpp_int &n)
{
    // basic edge cases
    if (n < 2)
        return true;
    if (n == 2 || n == 3)
        return false;
    if (n % 2 == 0)
        return true;

    cpp_int n_minus_1 = n - 1;
    cpp_int d = n_minus_1;
    int s = 0;
    while (d % 2 == 0)
    {
        d /= 2;
        s++;
    }

    // seeded with high_resolution_clock for better randomness than time(0)
    boost::random::mt19937 gen(static_cast<unsigned int>(high_resolution_clock::now().time_since_epoch().count()));
    boost::random::uniform_int_distribution<cpp_int> dist(2, n - 2);

    for (int i = 0; i < FIXED_K; ++i)
    {
        cpp_int a = dist(gen);

        // initial fermat check
        if (power(a, n_minus_1, n) != 1)
            return true;

        // downward extraction of roots
        bool passes_base = false;
        for (int j = 1; j <= s; ++j)
        {
            cpp_int exponent = n_minus_1 >> j;
            cpp_int prev = power(a, exponent, n);

            if (prev == n_minus_1)
            {
                passes_base = true; // found -1; passes for this base
                break;
            }
            else if (prev == 1)
            {
                continue; // still 1, continue taking square roots
            }
            else
            {
                return true; // found non-trivial square root!
            }
        }

        // final check on a^d if we never hit -1
        if (!passes_base && power(a, d, n) != 1)
            return true;
    }
    return false;
}

int main()
{
    string input_n;

    cout << "Enter n: ";
    if (!(cin >> input_n))
        return 0;

    cpp_int n(input_n);

    // timing start
    auto start = high_resolution_clock::now();

    bool composite = is_witness(n);

    // timing end
    auto stop = high_resolution_clock::now();

    duration<double, milli> duration_ms = stop - start;

    cout << "\n------------------------------------" << endl;
    if (composite)
    {
        cout << "RESULT: COMPOSITE" << endl;
    }
    else
    {
        cout << "RESULT: PROBABLE PRIME" << endl;
    }

    cout << "Time taken: " << fixed << setprecision(4)
         << duration_ms.count() << " ms" << endl;
    cout << "------------------------------------" << endl;

    return 0;
}