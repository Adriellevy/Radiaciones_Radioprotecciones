% =========================================================================
% TAREA: Generadores de 99mTc
% Resolución de consignas (Gráficos actualizados con caídas por elución)
% =========================================================================

clear; clc; close all;

% --- Parámetros Nucleares Fundamentales ---
T12_Mo = 65.94; 
T12_Tc = 6.0067; 
lambda_Mo = log(2) / T12_Mo; 
lambda_Tc = log(2) / T12_Tc; 
BR = 0.876; 
Rend_Elucion = 0.85; 

fprintf('====================================================\n');
fprintf(' RESULTADOS - GENERADORES DE 99mTc\n');
fprintf('====================================================\n\n');

%% --- PROBLEMA 1 ---
fprintf('--- PROBLEMA 1 ---\n');
A0_1 = 11.1; % GBq
Vol_1 = 30; % ml

% 1. Calibración (t=0, asumiendo equilibrio transitorio)
AMo0_1 = A0_1;
ATc0_1 = (lambda_Tc / (lambda_Tc - lambda_Mo)) * BR * AMo0_1;

% 2. Crecimiento hasta 1ra elución (t=0 a t=4 hs)
t1_a = linspace(0, 4, 100);
AMo1_a = AMo0_1 * exp(-lambda_Mo * t1_a);
ATc1_a = ATc0_1 * exp(-lambda_Tc * t1_a) + (lambda_Tc/(lambda_Tc-lambda_Mo))*BR*AMo0_1*(exp(-lambda_Mo*t1_a) - exp(-lambda_Tc*t1_a));

% 3. Crecimiento entre eluciones (t=4 a t=28 hs)
ATc_4_post = 0; % "se lo libra de tecnecio" (cae a 0)
t1_b = linspace(4, 28, 500);
dt1_b = t1_b - 4;
AMo0_1b = AMo1_a(end);
AMo1_b = AMo0_1b * exp(-lambda_Mo * dt1_b);
ATc1_b = ATc_4_post * exp(-lambda_Tc * dt1_b) + (lambda_Tc/(lambda_Tc-lambda_Mo))*BR*AMo0_1b*(exp(-lambda_Mo*dt1_b) - exp(-lambda_Tc*dt1_b));

% Elución definitiva (t=28 hs)
ATc_el_1 = ATc1_b(end) * Rend_Elucion;
ATc_uso_1 = ATc_el_1 * exp(-lambda_Tc * 11);
C_1 = ATc_uso_1 / Vol_1;
fprintf('Concentración de actividad al uso (P1): %.4f GBq/ml\n\n', C_1);

% 4. Comportamiento post-elución definitiva para el gráfico
ATc_28_post = ATc1_b(end) * (1 - Rend_Elucion);
t1_c = linspace(28, 35, 100);
dt1_c = t1_c - 28;
AMo0_1c = AMo1_b(end);
AMo1_c = AMo0_1c * exp(-lambda_Mo * dt1_c);
ATc1_c = ATc_28_post * exp(-lambda_Tc * dt1_c) + (lambda_Tc/(lambda_Tc-lambda_Mo))*BR*AMo0_1c*(exp(-lambda_Mo*dt1_c) - exp(-lambda_Tc*dt1_c));

% Concatenar arrays. Al unir el fin de una etapa con el inicio de otra,
% MATLAB dibujará una línea vertical recta que representa la elución.
t_plot1 = [t1_a, t1_b, t1_c];
AMo_plot1 = [AMo1_a, AMo1_b, AMo1_c];
ATc_plot1 = [ATc1_a, ATc1_b, ATc1_c];

figure('Name', 'Problema 1');
plot(t_plot1, AMo_plot1, 'b', 'LineWidth', 2); hold on;
plot(t_plot1, ATc_plot1, 'r', 'LineWidth', 2);
xline(4, '--k', '1ra Elución (Librado)', 'LabelHorizontalAlignment', 'left');
xline(28, '--k', 'Elución Definitiva', 'LabelHorizontalAlignment', 'left');
title('Problema 1: Evolución de Actividad (con extracciones)');
xlabel('Tiempo desde calibración (horas)'); ylabel('Actividad (GBq)');
legend('^{99}Mo', '^{99m}Tc', 'Location', 'northeast'); grid on;


%% --- PROBLEMA 2 ---
fprintf('--- PROBLEMA 2 ---\n');
A0_2 = 1.85; % GBq
Vol_2 = 15; % ml

% 1. Calibración (t=0)
AMo0_2 = A0_2;
ATc0_2 = (lambda_Tc / (lambda_Tc - lambda_Mo)) * BR * AMo0_2;

% 2. Crecimiento hasta 1ra elución (t=0 a t=2 hs)
t2_a = linspace(0, 2, 100);
AMo2_a = AMo0_2 * exp(-lambda_Mo * t2_a);
ATc2_a = ATc0_2 * exp(-lambda_Tc * t2_a) + (lambda_Tc/(lambda_Tc-lambda_Mo))*BR*AMo0_2*(exp(-lambda_Mo*t2_a) - exp(-lambda_Tc*t2_a));

% 3. Crecimiento entre eluciones (t=2 a t=10 hs)
ATc_2_post = ATc2_a(end) * (1 - Rend_Elucion); % Se descarta el 85%, queda el 15% adentro
t2_b = linspace(2, 10, 400);
dt2_b = t2_b - 2;
AMo0_2b = AMo2_a(end);
AMo2_b = AMo0_2b * exp(-lambda_Mo * dt2_b);
ATc2_b = ATc_2_post * exp(-lambda_Tc * dt2_b) + (lambda_Tc/(lambda_Tc-lambda_Mo))*BR*AMo0_2b*(exp(-lambda_Mo*dt2_b) - exp(-lambda_Tc*dt2_b));

% Elución definitiva (t=10 hs)
ATc_el_2 = ATc2_b(end) * Rend_Elucion;
ATc_uso_2 = ATc_el_2 * exp(-lambda_Tc * 2);
C_2 = ATc_uso_2 / Vol_2;
fprintf('Concentración de actividad al uso (P2): %.4f GBq/ml\n\n', C_2);

% 4. Comportamiento post-elución definitiva para el gráfico
ATc_10_post = ATc2_b(end) * (1 - Rend_Elucion);
t2_c = linspace(10, 15, 100);
dt2_c = t2_c - 10;
AMo0_2c = AMo2_b(end);
AMo2_c = AMo0_2c * exp(-lambda_Mo * dt2_c);
ATc2_c = ATc_10_post * exp(-lambda_Tc * dt2_c) + (lambda_Tc/(lambda_Tc-lambda_Mo))*BR*AMo0_2c*(exp(-lambda_Mo*dt2_c) - exp(-lambda_Tc*dt2_c));

t_plot2 = [t2_a, t2_b, t2_c];
AMo_plot2 = [AMo2_a, AMo2_b, AMo2_c];
ATc_plot2 = [ATc2_a, ATc2_b, ATc2_c];

figure('Name', 'Problema 2');
plot(t_plot2, AMo_plot2, 'b', 'LineWidth', 2); hold on;
plot(t_plot2, ATc_plot2, 'r', 'LineWidth', 2);
xline(2, '--k', 'Elución Descarte', 'LabelHorizontalAlignment', 'left');
xline(10, '--k', 'Elución Definitiva', 'LabelHorizontalAlignment', 'left');
title('Problema 2: Evolución de Actividad (con extracciones)');
xlabel('Tiempo desde calibración (horas)'); ylabel('Actividad (GBq)');
legend('^{99}Mo', '^{99m}Tc', 'Location', 'northeast'); grid on;

%% --- PROBLEMA 3 ---
fprintf('--- PROBLEMA 3 ---\n');
A0_3 = 18.5; % GBq
t_pre_3 = 48; % 13 Oct 08hs - 11 Oct 08hs
Vol_3 = 30; % ml

A_Mo_pre_3 = A0_3 * exp(-lambda_Mo * t_pre_3);
t_max = (1 / (lambda_Tc - lambda_Mo)) * log(lambda_Tc / lambda_Mo);
A_Tc_lim_3 = (lambda_Tc / (lambda_Tc - lambda_Mo)) * BR * A_Mo_pre_3;
A_Tc_gen_3 = A_Tc_lim_3 * (exp(-lambda_Mo * t_max) - exp(-lambda_Tc * t_max));
A_Tc_el_3 = A_Tc_gen_3 * Rend_Elucion;
C_max = A_Tc_el_3 / Vol_3;

fprintf('Tiempo óptimo de elución (equilibrio transitorio): %.2f hs\n', t_max);
fprintf('Máxima concentración obtenible: %.4f GBq/ml\n', C_max);