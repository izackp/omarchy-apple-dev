//
//  Café+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias CaféCoreDataPropertiesSet = NSSet

extension Café {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<Café> {
        return NSFetchRequest<Café>(entityName: "Café")
    }

    @NSManaged public var x: String?

}

extension Café : Identifiable {

}
