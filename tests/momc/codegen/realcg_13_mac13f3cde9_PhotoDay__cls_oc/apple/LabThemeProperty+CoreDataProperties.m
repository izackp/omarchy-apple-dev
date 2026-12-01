//
//  LabThemeProperty+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "LabThemeProperty+CoreDataProperties.h"

@implementation LabThemeProperty (CoreDataProperties)

+ (NSFetchRequest<LabThemeProperty *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"LabThemeProperty"];
}

@dynamic code;
@dynamic filterable;
@dynamic identifier;
@dynamic labId;
@dynamic position;
@dynamic primary;
@dynamic title;
@dynamic titlePluralize;
@dynamic values_count;
@dynamic associatedJobs;
@dynamic themePropertyValueList;

@end
