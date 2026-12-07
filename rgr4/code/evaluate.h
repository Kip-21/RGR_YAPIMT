#pragma once

enum EvaluateStatus {
    Success = 0,
    InvalidArgument = 1,
    Overflow = 2
};

extern "C" int __cdecl evaluate(double x, double* result);
