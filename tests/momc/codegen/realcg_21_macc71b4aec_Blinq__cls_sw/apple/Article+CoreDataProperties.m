//
//  Article+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Article+CoreDataProperties.h"

@implementation Article (CoreDataProperties)

+ (NSFetchRequest<Article *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Article"];
}

@dynamic content;
@dynamic identifier;
@dynamic imageUrl;
@dynamic title;

@end
