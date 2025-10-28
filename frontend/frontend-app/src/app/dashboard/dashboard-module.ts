// src/app/dashboard/dashboard-module.ts
import { NgModule } from '@angular/core';
import { RouterModule } from '@angular/router';
import { dashboardRoutes } from './dashboard-routing-module';

// Import standalone components
import { Layout } from './layout/layout';
import { Main } from './main/main';
import { Reports } from './reports/reports';
import { AlertsComponent } from './alerts/alerts';
import { Sources } from './sources/sources';
import { AnalysisComponent } from './analysis/analysis';
import { RulesSops } from '../mangaement/management/rules-sops/rules-sops';
import { Settings } from '../mangaement/management/settings/settings';
import { Users } from '../mangaement/management/users/users';

@NgModule({
  imports: [
    RouterModule.forChild(dashboardRoutes),
    Layout,
    Main,
    Reports,
    AlertsComponent,
    Sources,
    AnalysisComponent,
    RulesSops,
    Settings,
    Users,
  ],
})
export class DashboardModule {}
