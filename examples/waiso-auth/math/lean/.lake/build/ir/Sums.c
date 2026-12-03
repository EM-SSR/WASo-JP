// Lean compiler output
// Module: Sums
// Imports: public import Init public meta import Init
#include <lean/lean.h>
#if defined(__clang__)
#pragma clang diagnostic ignored "-Wunused-parameter"
#pragma clang diagnostic ignored "-Wunused-label"
#elif defined(__GNUC__) && !defined(__CLANG__)
#pragma GCC diagnostic ignored "-Wunused-parameter"
#pragma GCC diagnostic ignored "-Wunused-label"
#pragma GCC diagnostic ignored "-Wunused-but-set-variable"
#endif
#ifdef __cplusplus
extern "C" {
#endif
uint8_t lean_nat_dec_eq(lean_object*, lean_object*);
lean_object* lean_nat_sub(lean_object*, lean_object*);
lean_object* lean_nat_add(lean_object*, lean_object*);
LEAN_EXPORT lean_object* lp_sums_Sums_sumTo(lean_object*, lean_object*);
LEAN_EXPORT lean_object* lp_sums_Sums_sumTo___boxed(lean_object*, lean_object*);
LEAN_EXPORT lean_object* lp_sums_Sums_sumTo(lean_object* v_f_1_, lean_object* v_x_2_){
_start:
{
lean_object* v_zero_3_; uint8_t v_isZero_4_; 
v_zero_3_ = lean_unsigned_to_nat(0u);
v_isZero_4_ = lean_nat_dec_eq(v_x_2_, v_zero_3_);
if (v_isZero_4_ == 1)
{
lean_dec_ref(v_f_1_);
return v_zero_3_;
}
else
{
lean_object* v_one_5_; lean_object* v_n_6_; lean_object* v___x_7_; lean_object* v___x_8_; lean_object* v___x_9_; 
v_one_5_ = lean_unsigned_to_nat(1u);
v_n_6_ = lean_nat_sub(v_x_2_, v_one_5_);
lean_inc_ref(v_f_1_);
v___x_7_ = lp_sums_Sums_sumTo(v_f_1_, v_n_6_);
v___x_8_ = lean_apply_1(v_f_1_, v_n_6_);
v___x_9_ = lean_nat_add(v___x_7_, v___x_8_);
lean_dec(v___x_8_);
lean_dec(v___x_7_);
return v___x_9_;
}
}
}
LEAN_EXPORT lean_object* lp_sums_Sums_sumTo___boxed(lean_object* v_f_10_, lean_object* v_x_11_){
_start:
{
lean_object* v_res_12_; 
v_res_12_ = lp_sums_Sums_sumTo(v_f_10_, v_x_11_);
lean_dec(v_x_11_);
return v_res_12_;
}
}
lean_object* initialize_Init(uint8_t builtin);
lean_object* initialize_Init(uint8_t builtin);
void lean_initialize_runtime_module();
static bool _G_initialized = false;
LEAN_EXPORT lean_object* initialize_sums_Sums(uint8_t builtin) {
lean_object * res;
if (_G_initialized) return lean_io_result_mk_ok(lean_box(0));
_G_initialized = true;
lean_initialize_runtime_module();
res = initialize_Init(builtin);
if (lean_io_result_is_error(res)) return res;
lean_dec_ref(res);
res = initialize_Init(builtin);
if (lean_io_result_is_error(res)) return res;
lean_dec_ref(res);
return lean_io_result_mk_ok(lean_box(0));
}
#ifdef __cplusplus
}
#endif
