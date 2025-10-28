import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';
import { RulesSops } from './management/rules-sops/rules-sops';
import { Users } from './management/users/users';
import { Settings } from './management/settings/settings';

const routes: Routes = [
  { path: 'rules-sops', component: RulesSops },
  { path: 'users', component: Users },
  { path: 'settings', component: Settings },
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class ManagementRoutingModule { }
