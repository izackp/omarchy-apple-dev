//
//  Under_score+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias Under_scoreCoreDataPropertiesSet = NSSet

extension Under_score {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<Under_score> {
        return NSFetchRequest<Under_score>(entityName: "Under_score")
    }

    @NSManaged public var a: String?

}

extension Under_score : Identifiable {

}
