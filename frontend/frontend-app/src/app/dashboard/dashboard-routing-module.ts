// src/app/dashboard/dashboard-routing-module.ts
import { Routes } from '@angular/router';
import { Layout } from './layout/layout';
import { Main } from './main/main';
import { Reports } from './reports/reports';
import { AlertsComponent } from './alerts/alerts';
import { Sources } from './sources/sources';
import { AnalysisComponent } from './analysis/analysis';
import { RulesSops } from '../mangaement/management/rules-sops/rules-sops';
import { Settings } from '../mangaement/management/settings/settings';
import { Users } from '../mangaement/management/users/users';

export const dashboardRoutes: Routes = [
  {
    path: '',
    component: Layout,
    children: [
      { path: 'dashboard', component: Main }, 
      { path: 'sources', component: Sources },              // /dashboard
      { path: 'reports', component: Reports },    // /dashboard/reports
      { path: 'alerts', component: AlertsComponent },      // /dashboard/alerts
          // /dashboard/sources
      { path: 'analysis', component: AnalysisComponent },  // /dashboard/analysis
      { path: 'rulessop', component: RulesSops }, // /dashboard/rulessop
      { path: 'users', component: Users },        // /dashboard/users
      { path: 'settings', component: Settings },  // /dashboard/settings
    ],
  },
];
