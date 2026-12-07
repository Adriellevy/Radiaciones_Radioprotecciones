% =========================================================================
% TAREA: Efecto Compton en Cristal de Centelleo
% Resolucion de consignas a, b, c, d, e
% Energias incidentes: 140 keV, 511 keV, 662 keV y 1 MeV (1000 keV)
% =========================================================================

clear; clc; close all;

% --- Parametros Fundamentales ---
E0 = 511; % Energia en reposo del electron (keV)
E_gamma = [140, 511, 662, 1000]; % keV
etiquetas = {'140 keV (^{99m}Tc)', '511 keV (Aniquilacion)', '662 keV (^{137}Cs)', '1000 keV (1 MeV)'};
colores = {'#1f77b4', '#2ca02c', '#d62728', '#9467bd'};

% Vector de angulos (0 a 180 grados)
theta_deg = linspace(0, 180, 500);
theta_rad = deg2rad(theta_deg);

fprintf('=======================================================================\n');
fprintf(' EFECTO COMPTON EN CRISTAL DE CENTELLEO - RESULTADOS NUMERICOS\n');
fprintf('=======================================================================\n');
fprintf('Energia del electron en reposo E0 = %d keV\n\n', E0);

%% --- CONSIGNA (c): RETRODISPERSION (theta = 180 deg) ---
fprintf('-----------------------------------------------------------------------\n');
fprintf('CONSIGNA (c): CASO DE RETRODISPERSION (theta = 180 deg, cos(theta) = -1)\n');
fprintf('-----------------------------------------------------------------------\n');
fprintf('%-18s | %-12s | %-20s | %-20s\n', 'E_incidente (keV)', 'alpha (E/E0)', 'E_foton 180 (keV)', 'E_electron 180 (keV)');
fprintf('-----------------------------------------------------------------------\n');

E_foton_180 = zeros(size(E_gamma));
E_elec_180  = zeros(size(E_gamma));

for i = 1:length(E_gamma)
    E = E_gamma(i);
    alpha = E / E0;
    % E_prime = E / (1 + 2*alpha)
    E_foton_180(i) = E / (1 + 2 * alpha);
    % E_e = E - E_prime = E * (2*alpha / (1 + 2*alpha))
    E_elec_180(i) = E - E_foton_180(i);
    
    fprintf('%-18.1f | %-12.4f | %-20.4f | %-20.4f\n', E, alpha, E_foton_180(i), E_elec_180(i));
end

%% --- CONSIGNA (e): CONTINUO Y BORDE COMPTON ---
fprintf('\n-----------------------------------------------------------------------\n');
fprintf('CONSIGNA (e): INTERVALO CONTINUO COMPTON Y UBICACION DEL BORDE COMPTON\n');
fprintf('-----------------------------------------------------------------------\n');
fprintf('%-18s | %-25s | %-25s\n', 'E_incidente (keV)', 'Continuo Compton (keV)', 'Borde Compton E_C (keV)');
fprintf('-----------------------------------------------------------------------\n');
for i = 1:length(E_gamma)
    fprintf('%-18.1f | [0.00 , %6.2f]            | %-25.2f\n', E_gamma(i), E_elec_180(i), E_elec_180(i));
end

%% --- GRAFICOS ---
% Crear carpeta para figuras si no existe
if ~exist('graficos', 'dir')
    mkdir('graficos');
end

% FIGURA A: Energia del foton dispersado vs theta
figA = figure('Name', 'Consigna a: Foton Dispersado', 'Position', [100, 100, 800, 550]);
hold on; grid on; box on;
for i = 1:length(E_gamma)
    E = E_gamma(i);
    alpha = E / E0;
    Ef = E ./ (1 + alpha * (1 - cos(theta_rad)));
    plot(theta_deg, Ef, 'LineWidth', 2, 'Color', colores{i}, 'DisplayName', [num2str(E), ' keV']);
    plot(180, Ef(end), 'o', 'MarkerFaceColor', colores{i}, 'MarkerEdgeColor', 'k', 'HandleVisibility', 'off');
    text(145, Ef(end) + 15, sprintf('%.1f keV', Ef(end)), 'Color', colores{i}, 'FontWeight', 'bold');
end
title('Consigna a: Energía del Fotón Dispersado E_{\gamma''} vs. Ángulo \theta', 'FontSize', 12);
xlabel('Ángulo de dispersión \theta (grados)', 'FontSize', 11);
ylabel('Energía del fotón dispersado E_{\gamma''} (keV)', 'FontSize', 11);
xlim([0 180]); xticks(0:30:180);
legend('Location', 'northeast', 'FontSize', 10);
saveas(figA, 'graficos/matlab_grafico_a_fotones.png');

% FIGURA B: Energia cinetica del electron dispersado vs theta
figB = figure('Name', 'Consigna b: Electron Dispersado', 'Position', [150, 150, 800, 550]);
hold on; grid on; box on;
for i = 1:length(E_gamma)
    E = E_gamma(i);
    alpha = E / E0;
    Ef = E ./ (1 + alpha * (1 - cos(theta_rad)));
    Ee = E - Ef;
    plot(theta_deg, Ee, 'LineWidth', 2, 'Color', colores{i}, 'DisplayName', [num2str(E), ' keV']);
    plot(180, Ee(end), 's', 'MarkerFaceColor', colores{i}, 'MarkerEdgeColor', 'k', 'HandleVisibility', 'off');
    text(130, Ee(end) - 18, sprintf('E_{e,max} = %.1f keV', Ee(end)), 'Color', colores{i}, 'FontWeight', 'bold');
end
title('Consigna b: Energía Cinética del Electrón Dispersado E_e vs. Ángulo \theta', 'FontSize', 12);
xlabel('Ángulo de dispersión \theta (grados)', 'FontSize', 11);
ylabel('Energía cinética del electrón E_e (keV)', 'FontSize', 11);
xlim([0 180]); xticks(0:30:180);
legend('Location', 'northwest', 'FontSize', 10);
saveas(figB, 'graficos/matlab_grafico_b_electrones.png');

% FIGURA COMPARATIVA (Panel 1x2)
figC = figure('Name', 'Comparativa Foton vs Electron', 'Position', [200, 200, 1100, 500]);
subplot(1, 2, 1);
hold on; grid on; box on;
for i = 1:length(E_gamma)
    E = E_gamma(i);
    alpha = E / E0;
    Ef = E ./ (1 + alpha * (1 - cos(theta_rad)));
    plot(theta_deg, Ef, 'LineWidth', 2, 'Color', colores{i}, 'DisplayName', [num2str(E), ' keV']);
end
title('(a) Fotón Dispersado E_{\gamma''}(\theta)');
xlabel('\theta (grados)'); ylabel('E_{\gamma''} (keV)');
xlim([0 180]); xticks(0:30:180); legend('Location', 'northeast');

subplot(1, 2, 2);
hold on; grid on; box on;
for i = 1:length(E_gamma)
    E = E_gamma(i);
    alpha = E / E0;
    Ef = E ./ (1 + alpha * (1 - cos(theta_rad)));
    Ee = E - Ef;
    plot(theta_deg, Ee, 'LineWidth', 2, 'Color', colores{i}, 'DisplayName', [num2str(E), ' keV']);
end
title('(b) Electrón Dispersado E_e(\theta)');
xlabel('\theta (grados)'); ylabel('E_e (keV)');
xlim([0 180]); xticks(0:30:180); legend('Location', 'northwest');
saveas(figC, 'graficos/matlab_grafico_comparativo.png');

fprintf('\nCalculos y figuras guardadas exitosamente.\n');

