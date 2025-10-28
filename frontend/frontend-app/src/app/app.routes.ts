import { Routes } from '@angular/router';
import { AlertsComponent } from './dashboard/alerts/alerts';

export const routes: Routes = [
    { path: 'login', loadComponent: () => import('./auth/login/login').then(m => m.Login) },
    { path: 'dashboard', loadChildren: () => import('./dashboard/dashboard-module').then(m => m.DashboardModule) },
    { path: 'audit', component: AlertsComponent },
    { path: '', redirectTo: 'login', pathMatch: 'full' }
];
