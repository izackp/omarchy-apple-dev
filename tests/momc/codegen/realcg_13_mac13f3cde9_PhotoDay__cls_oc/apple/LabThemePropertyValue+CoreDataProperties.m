//
//  LabThemePropertyValue+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "LabThemePropertyValue+CoreDataProperties.h"

@implementation LabThemePropertyValue (CoreDataProperties)

+ (NSFetchRequest<LabThemePropertyValue *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"LabThemePropertyValue"];
}

@dynamic exId;
@dynamic identifier;
@dynamic labThemePropertyId;
@dynamic position;
@dynamic value;
@dynamic labThemeProperty;

@end
